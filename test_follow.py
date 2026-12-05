import subprocess
import tempfile
import unittest
from pathlib import Path

from follow import build_state, git_files, parse_intake, survey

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


if __name__ == "__main__":
    unittest.main()
