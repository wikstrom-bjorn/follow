import subprocess
import sys
import unittest
from pathlib import Path

AULA = Path(__file__).resolve().parent / "eval" / "aula" / "codex"


class AulaFixtureChecks(unittest.TestCase):
    def test_fixture_is_deterministic(self):
        brief = AULA / "codex-brief-fixture.md"
        before = brief.read_text(encoding="utf-8")
        subprocess.run([sys.executable, "-B", str(AULA / "codex-run-fixture.py")],
                       check=True, cwd=AULA, capture_output=True, text=True)
        self.assertEqual(before, brief.read_text(encoding="utf-8"))

    def test_brief_keeps_the_method_rules(self):
        text = (AULA / "codex-brief-fixture.md").read_text(encoding="utf-8")
        self.assertIn("HYPOTES, ej verifierad", text)
        self.assertIn("Riskbeslut", text)
        self.assertIn("okänt från intake", text)
        self.assertIn("beslutsägare", text)
        self.assertNotIn("verifierad effekt", text.lower())


if __name__ == "__main__":
    unittest.main()
