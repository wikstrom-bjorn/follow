import argparse
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import follow
from follow import build_state, free_path, git_files, parse_intake, survey

INTAKE = """# Intake – Testprojekt

## 1. Produkt och syfte

### Vad gör produkten, i en mening?
- svar: Fördelar servicetider.
- status: DOK

### Hur görs arbetet i dag utan produkten?
- svar: Manuellt i receptionen.
- status: TEAM

### Vem berörs utan att själv använda den?
- svar:
- status: DOK

## 2. Användare och berörda

### Vilka kan inte säga nej till att användas?
- svar: Boende.
- status: okänt
"""


class IntakeChecks(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.dict("os.environ", {"FOLLOW_LANG": "sv"})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.entries = parse_intake(INTAKE)
        self.state, self.unknown = build_state(self.entries, "Testprojekt")

    def test_status_mapping(self):
        statuses = [e["status"] for e in self.entries]
        self.assertEqual(statuses, ["DOK", "TEAM", "OKÄNT", "OKÄNT"])

    def test_empty_answer_is_always_unknown(self):
        self.assertEqual(self.entries[2]["status"], "OKÄNT")

    def test_state_separates_documented_from_team(self):
        self.assertEqual([s["id"] for s in self.state["sources"]], ["D1"])
        self.assertEqual([t["id"] for t in self.state["team"]], ["T1"])
        self.assertIn("Fördelar servicetider.", self.state["sources"][0]["text"])

    def test_unknowns_are_carried_as_questions(self):
        self.assertEqual(len(self.unknown), 2)
        self.assertIn("Vem berörs", self.unknown[0])

    def test_no_events_are_invented(self):
        self.assertEqual(self.state["events"], [])

    def test_git_files_reads_only_tracked(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            subprocess.run(["git", "-C", tmp, "init", "-q"], check=True)
            (folder / "sparad.md").write_text("# A\n\nEn spårad rad som är tillräckligt lång för att räknas.")
            (folder / "osparad.md").write_text("# B\n\nEn ospårad rad som är tillräckligt lång för att räknas.")
            subprocess.run(["git", "-C", tmp, "add", "sparad.md"], check=True)
            names = [p.name for p in git_files(folder)]
            self.assertIn("sparad.md", names)
            self.assertNotIn("osparad.md", names)

    def test_survey_marks_source_and_team(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "README.md").write_text(
                "# Projekt\n\n"
                "Var lagras data? Lokalt under ~/.local/share och ~/.cache; bara användaren kan komma åt dem.\n\n"
                "Vi tror att alla användare har appen och använder produkten dagligen.\n",
                encoding="utf-8",
            )
            entries = survey(folder, "Test")
            by_q = {e["question"]: e for e in entries}
            dok = by_q["Var lagras de, hur länge, och vem kan komma åt dem?"]
            team = by_q["Vem använder produkten dagligen?"]
            self.assertEqual(dok["status"], "DOK")
            self.assertIn("README.md", dok["kalla"])
            self.assertEqual(team["status"], "TEAM")
            self.assertGreaterEqual(sum(1 for e in entries if e["status"] == "OKÄNT"), 30)


class ReviewChecks(unittest.TestCase):
    INTAKE = ("# Intake – Test\n\n## Sektion\n\n### Vad gör produkten?\n"
              "- svar: Fördelar tider.\n- status: DOK\n")

    def run_mocked(self, intake):
        with mock.patch.object(follow.workshop, "questions", return_value=[]), \
             mock.patch.object(follow.workshop, "cards", return_value=[]), \
             mock.patch.object(follow.workshop, "premortem", return_value=[]):
            return follow.run_review(intake, "subq", "modell-x")

    def test_review_restores_provider_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            intake = Path(tmp) / "intake.md"
            intake.write_text(self.INTAKE, encoding="utf-8")
            before = (follow.workshop.PROVIDER, follow.workshop.MODEL, follow.workshop.SUBQ_MODEL)
            text, summary = self.run_mocked(intake)
            after = (follow.workshop.PROVIDER, follow.workshop.MODEL, follow.workshop.SUBQ_MODEL)
            self.assertIsNotNone(text)
            self.assertEqual(before, after)
            self.assertEqual(summary.split(" → ")[0], "1 dokumenterade, 0 teamuppgifter, 0 okända")

    def test_review_does_not_accumulate_model_calls(self):
        with tempfile.TemporaryDirectory() as tmp:
            intake = Path(tmp) / "intake.md"
            intake.write_text(self.INTAKE, encoding="utf-8")
            follow.workshop.raw.append({"prompt": "gammalt", "svar": "{}"})
            text, _ = self.run_mocked(intake)
            self.assertIsNotNone(text)
            self.assertEqual(follow.workshop.raw, [])

    def test_review_reports_unreachable_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            intake = Path(tmp) / "intake.md"
            intake.write_text(self.INTAKE, encoding="utf-8")
            with mock.patch.object(follow.workshop, "questions",
                                   side_effect=OSError("connection refused")):
                text, summary = follow.run_review(intake, None, None)
            self.assertIsNone(text)
            self.assertIn("kunde inte nå modellen", summary)


class OutputChecks(unittest.TestCase):
    def test_free_path_numbers_existing_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "brief.md"
            first.write_text("a", encoding="utf-8")
            second = free_path(first)
            self.assertEqual(second.name, "brief-02.md")
            second.write_text("b", encoding="utf-8")
            self.assertEqual(free_path(first).name, "brief-03.md")

    def test_review_refuses_an_existing_explicit_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "brief.md"
            out.write_text("x", encoding="utf-8")
            args = argparse.Namespace(intake="saknas.md", out=str(out),
                                      provider=None, model=None)
            with mock.patch.object(follow, "run_review") as review:
                self.assertEqual(follow.cmd_review(args), 2)
                review.assert_not_called()
            self.assertEqual(out.read_text(encoding="utf-8"), "x")

    def test_interactive_saves_after_each_answer(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "intake.md"
            answers = iter(["Lokalt i SQLite.", "dok", ""] + [""] * 200)
            with mock.patch("builtins.input", lambda prompt="": next(answers)), \
                 mock.patch("sys.stderr", io.StringIO()):
                follow.ask(out, "Test")
            text = out.read_text(encoding="utf-8")
            self.assertIn("- svar: Lokalt i SQLite.", text)
            self.assertIn("- status: DOK", text)
            self.assertGreaterEqual(text.count("- status: OKÄNT"), 30)


class TrackChecks(unittest.TestCase):
    def test_track_creates_intake_before_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "README.md").write_text("# Projekt\n\n" + "En längre beskrivning. " * 10,
                                            encoding="utf-8")
            out, message, code = follow.track(folder)
            self.assertIsNone(out)
            self.assertEqual(code, 2)
            self.assertIn("intake.md", message)
            self.assertTrue((folder / "follow" / "intake.md").exists())

    def test_track_aborts_on_empty_intake(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "follow").mkdir()
            (folder / "follow" / "intake.md").write_text("# Intake – Tom\n", encoding="utf-8")
            out, message, code = follow.track(folder)
            self.assertIsNone(out)
            self.assertEqual(code, 1)
            self.assertIn("Inga DOK- eller TEAM-svar", message)


class ProviderChecks(unittest.TestCase):
    def test_auto_picks_subq_with_a_key(self):
        with mock.patch.dict("os.environ", {"SUBQ_API_KEY": "x"}):
            self.assertEqual(follow.resolve_provider("auto"), "subq")

    def test_auto_picks_ollama_without_a_key(self):
        with mock.patch.dict("os.environ", {}, clear=True):
            self.assertEqual(follow.resolve_provider("auto"), "ollama")

    def test_auto_scope_sets_and_restores(self):
        with tempfile.TemporaryDirectory() as tmp:
            intake = Path(tmp) / "intake.md"
            intake.write_text(ReviewChecks.INTAKE, encoding="utf-8")
            before = (follow.workshop.PROVIDER, follow.workshop.MODEL,
                      follow.workshop.SUBQ_MODEL)
            with mock.patch.dict("os.environ", {"SUBQ_API_KEY": "x"}):
                with follow.provider_scope("auto", "modell-x") as used:
                    self.assertEqual(used, "subq")
                    self.assertEqual(follow.workshop.PROVIDER, "subq")
            after = (follow.workshop.PROVIDER, follow.workshop.MODEL,
                     follow.workshop.SUBQ_MODEL)
            self.assertEqual(before, after)

    def test_unknown_provider_is_rejected(self):
        with self.assertRaises(ValueError):
            follow.resolve_provider("moln")
        with tempfile.TemporaryDirectory() as tmp:
            intake = Path(tmp) / "intake.md"
            intake.write_text(ReviewChecks.INTAKE, encoding="utf-8")
            text, summary = follow.run_review(intake, "moln", None)
            self.assertIsNone(text)
            self.assertIn("okänd leverantör", summary)


class LanguageChecks(unittest.TestCase):
    def test_english_is_the_fallback(self):
        with mock.patch.dict("os.environ", {}, clear=True):
            self.assertEqual(follow.lang(), "en")
            self.assertIn("What does the product do", follow.questions()[0][1])

    def test_swedish_system_locale(self):
        with mock.patch.dict("os.environ", {"LANG": "sv_SE.UTF-8"}, clear=True):
            self.assertEqual(follow.lang(), "sv")

    def test_explicit_language_wins(self):
        with mock.patch.dict("os.environ", {"LANG": "sv_SE.UTF-8",
                                           "FOLLOW_LANG": "en"}):
            self.assertEqual(follow.lang(), "en")
            entries = follow.parse_intake(follow.template("Test"))
            self.assertEqual(len(entries), 37)
            self.assertIn("What does the product do", entries[0]["question"])


class IngestChecks(unittest.TestCase):
    def test_text_files_are_stored_and_manifested(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            src = base / "src"
            (src / "docs").mkdir(parents=True)
            (src / "README.md").write_text("# Projekt\n", encoding="utf-8")
            (src / "docs" / "policy.md").write_text("Policy.", encoding="utf-8")
            (src / "bild.bin").write_bytes(b"\x00\x01")
            (src / ".git").mkdir()
            (src / ".git" / "config").write_text("hemlig", encoding="utf-8")
            out = base / "underlag"
            rows, skipped = follow.ingest([src], "dok", "https://exempel.test/x", out)
            self.assertEqual(len(rows), 2)
            self.assertEqual({r["typ"] for r in rows}, {"dok"})
            self.assertEqual({r["kalla"] for r in rows}, {"https://exempel.test/x"})
            self.assertFalse(any(r["bekraftad"] for r in rows))
            self.assertEqual(len((out / follow.MANIFEST).read_text(encoding="utf-8").splitlines()), 2)
            for row in rows:
                self.assertTrue((out / row["fil"]).is_file())
            self.assertEqual([reason for _, reason in skipped], ["binär"])

    def test_same_content_and_provenance_is_not_duplicated(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            src = base / "a.md"
            src.write_text("samma", encoding="utf-8")
            out = base / "underlag"
            first, _ = follow.ingest([src], "dok", "k1", out)
            second, _ = follow.ingest([src], "dok", "k1", out)
            third, _ = follow.ingest([src], "team", "k1", out)
            self.assertEqual((len(first), len(second), len(third)), (1, 0, 1))
            self.assertEqual(len((out / follow.MANIFEST).read_text(encoding="utf-8").splitlines()), 2)

    def test_confirmation_is_recorded_only_when_given(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            src = base / "a.md"
            src.write_text("x", encoding="utf-8")
            out = base / "underlag"
            rows, _ = follow.ingest([src], "extern", "k2", out, bekrafta=True)
            self.assertTrue(rows[0]["bekraftad"])

    def test_bad_type_missing_source_and_missing_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            src = base / "a.md"
            src.write_text("x", encoding="utf-8")
            with self.assertRaises(ValueError):
                follow.ingest([src], "okand", "k", base / "underlag")
            with self.assertRaises(ValueError):
                follow.ingest([src], "dok", "  ", base / "underlag")
            with self.assertRaises(FileNotFoundError):
                follow.ingest([base / "saknas"], "dok", "k", base / "underlag")


class ManifestChecks(unittest.TestCase):
    def make(self, root: Path):
        underlag = root / "follow" / "underlag" / "abc"
        underlag.mkdir(parents=True)
        (underlag / "policy.md").write_text("Rad ett.\n\nRad två.", encoding="utf-8")
        (underlag / "team.md").write_text("Vi tror X.", encoding="utf-8")
        (underlag / "extern.md").write_text("Villkor.", encoding="utf-8")
        rows = [
            {"fil": "abc/policy.md", "typ": "dok", "kalla": "https://x/policy"},
            {"fil": "abc/team.md", "typ": "team", "kalla": "möte 2026-12-06"},
            {"fil": "abc/extern.md", "typ": "extern", "kalla": "https://x/villkor"},
        ]
        (root / "follow" / "underlag" / follow.MANIFEST).write_text(
            "\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")

    def test_dok_and_team_keep_their_source_through_to_the_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make(root)
            entries = follow.manifest_entries(root)
            self.assertEqual([e["status"] for e in entries], ["DOK", "TEAM"])
            self.assertEqual(entries[0]["kalla"], "https://x/policy")
            self.assertIn("Rad ett. Rad två.", entries[0]["answer"])
            state, _ = follow.build_state(entries, "Test")
            self.assertIn("källa: https://x/policy", state["sources"][0]["text"])
            self.assertIn("källa: möte 2026-12-06", state["team"][0]["text"])

    def test_follows_own_workdir_is_not_project_material(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("Projektet.", encoding="utf-8")
            (root / "follow" / "underlag").mkdir(parents=True)
            (root / "follow" / "underlag" / "kopia.md").write_text("Kopia.", encoding="utf-8")
            text = follow.project_text(root, 10_000)
            self.assertIn("Projektet.", text)
            self.assertNotIn("Kopia.", text)

    def test_missing_manifest_is_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(follow.manifest_entries(Path(tmp)), [])

    def test_long_text_is_capped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            underlag = root / "follow" / "underlag"
            underlag.mkdir(parents=True)
            (underlag / "long.md").write_text("x" * 5000, encoding="utf-8")
            (underlag / follow.MANIFEST).write_text(
                json.dumps({"fil": "long.md", "typ": "dok", "kalla": "k"}) + "\n",
                encoding="utf-8")
            entry = follow.manifest_entries(root, max_chars=100)[0]
            self.assertLessEqual(len(entry["answer"]), 102)
            self.assertTrue(entry["answer"].endswith("…"))


class SurveyAIChecks(unittest.TestCase):
    def test_answers_are_checked_sourced_and_grounded(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            folder = base / "proj"
            folder.mkdir()
            (folder / "README.md").write_text(
                "# Projekt\n\nLagras lokalt i SQLite. 12 användare i dag.\n", encoding="utf-8")
            (base / "hemlig.md").write_text("Hemligt.", encoding="utf-8")
            entries = parse_intake(follow.template("Test"))
            q = [e["question"] for e in entries]
            data = {"answers": [
                {"question": q[0], "answer": "Lagras lokalt i SQLite.",
                 "status": "DOK", "kalla": "README.md"},
                {"question": q[1], "answer": "12 användare i dag.",
                 "status": "DOK", "kalla": "README.md"},
                {"question": q[2], "answer": "99 användare.",
                 "status": "DOK", "kalla": "README.md"},
                {"question": q[3], "answer": "Hemligt.",
                 "status": "DOK", "kalla": "../hemlig.md"},
                {"question": "Påhittad fråga?", "answer": "x",
                 "status": "DOK", "kalla": "README.md"},
                {"question": q[4], "answer": "Teamet tror lokal drift.",
                 "status": "TEAM", "kalla": None},
            ]}
            result = follow.checked_survey(data, folder, entries)
            self.assertEqual(result[0]["status"], "DOK")
            self.assertIn("AI-utkast", result[0]["kalla"])
            self.assertEqual(result[1]["status"], "DOK")
            self.assertEqual(result[2]["status"], "OKÄNT")   # påhittat tal
            self.assertEqual(result[3]["status"], "OKÄNT")   # utanför mappen
            self.assertEqual(result[4]["status"], "TEAM")
            self.assertNotIn("kalla", result[4])
            self.assertEqual(sum(1 for e in result if e["status"] != "OKÄNT"), 3)

    def test_survey_ai_reads_the_folder_and_restores_provider(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "README.md").write_text("# Projekt\n\nKörs lokalt.\n", encoding="utf-8")
            before = (follow.workshop.PROVIDER, follow.workshop.MODEL, follow.workshop.SUBQ_MODEL)
            with mock.patch.object(follow.workshop, "call",
                                   return_value={"answers": []}) as call:
                entries = follow.survey_ai(folder, "Test", "subq", "modell-x")
            after = (follow.workshop.PROVIDER, follow.workshop.MODEL, follow.workshop.SUBQ_MODEL)
            self.assertEqual(before, after)
            self.assertTrue(all(e["status"] == "OKÄNT" for e in entries))
            prompt = call.call_args[0][0]
            self.assertIn("README.md", prompt)
            self.assertIn("Körs lokalt.", prompt)

    def test_readme_comes_before_a_large_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "CHANGELOG.md").write_text("x" * 50_000, encoding="utf-8")
            (folder / "README.md").write_text("Viktigt innehåll.", encoding="utf-8")
            text = follow.project_text(folder, 1_000)
            self.assertIn("Viktigt innehåll.", text)
            self.assertLess(text.index("README.md"), text.index("CHANGELOG.md"))

    def test_survey_ai_needs_readable_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "bild.png").write_bytes(b"\x89PNG")
            with mock.patch.object(follow.workshop, "call") as call:
                with self.assertRaises(ValueError):
                    follow.survey_ai(folder, "Test")
                call.assert_not_called()


if __name__ == "__main__":
    unittest.main()
