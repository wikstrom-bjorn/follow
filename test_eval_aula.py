import json
import unittest
from pathlib import Path

import follow

AULA = Path(__file__).resolve().parent / "eval" / "aula" / "bjorn"


class AulaCaseChecks(unittest.TestCase):
    """Statiska kontroller av Björns körning. Codex äger sina filer själv."""

    def test_every_trace_names_its_provider_and_model(self):
        data = json.loads((AULA / "run.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(data["traces"]), 4)
        for trace in data["traces"]:
            with self.subTest(trace=trace.get("trace_id")):
                self.assertTrue(trace["trace_id"])
                self.assertIn(trace["provider"], ("ollama", "subq"))
                self.assertTrue(trace["model"])
                self.assertTrue(trace["routing"])

    def test_intake_keeps_unknowns_instead_of_guessing(self):
        entries = follow.parse_intake((AULA / "intake.md").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(entries), 30)
        self.assertTrue(any(e["status"] == "OKÄNT" for e in entries))
        for entry in entries:
            if entry["status"] != "OKÄNT":
                self.assertTrue(entry["answer"].strip())

    def test_both_briefs_are_hypotheses(self):
        for name in ("brief.md", "brief-savant.md"):
            text = (AULA / name).read_text(encoding="utf-8")
            with self.subTest(brief=name):
                self.assertIn("HYPOTES, ej verifierad", text)
                self.assertNotIn("| testat |", text)


if __name__ == "__main__":
    unittest.main()
