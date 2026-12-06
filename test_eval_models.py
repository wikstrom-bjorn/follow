import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import eval_models as e
import workshop

INTAKE = """# Intake – Test

## Sektion

### Vad gör produkten?
- svar: Fördelar tider.
- status: DOK
"""


class LoadCaseChecks(unittest.TestCase):
    def test_intake_md_becomes_a_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intake.md"
            path.write_text(INTAKE, encoding="utf-8")
            name, state = e.load_case(path)
            self.assertEqual(name, "Test")
            self.assertEqual(len(state["sources"]), 1)
            self.assertEqual(state["team"], [])

    def test_saved_run_with_a_map(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "korning.json"
            path.write_text(json.dumps({"karta_före": {"case": "K", "sources": []},
                                        "kort_efter": []}), encoding="utf-8")
            name, state = e.load_case(path)
            self.assertEqual(name, "K")
            self.assertEqual(state["sources"], [])

    def test_empty_intake_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tom.md"
            path.write_text("# Intake – Tom\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                e.load_case(path)


class CostChecks(unittest.TestCase):
    def test_savant_prices(self):
        usage = {"input_tokens": 1_000_000,
                 "input_tokens_details": {"cached_tokens": 500_000},
                 "output_tokens": 1_000_000}
        self.assertEqual(e.cost(usage)["usd"], 0.555)

    def test_no_usage_is_zero(self):
        self.assertEqual(e.cost(None), {"input": 0, "cached": 0, "output": 0, "usd": 0.0})


class ProviderChecks(unittest.TestCase):
    def test_subq_needs_a_key(self):
        self.assertTrue(e.available("ollama", key_present=False))
        self.assertFalse(e.available("subq", key_present=False))
        self.assertTrue(e.available("subq", key_present=True))


class RunChecks(unittest.TestCase):
    def test_failures_are_rows_and_state_is_restored(self):
        before = (workshop.PROVIDER, workshop.MODEL, workshop.SUBQ_MODEL)
        answers = {"questions": [{"topic": "a", "question": "b"}],
                   "cards": ValueError("Ogiltigt kort.")}

        def fake(step, state):
            value = answers[step]
            if isinstance(value, Exception):
                raise value
            return value

        with mock.patch.object(e, "run_step", side_effect=fake):
            rows = e.run_case({"sources": [], "team": []}, "Test", "subq",
                              "subq-savant-1.4", ("questions", "cards"), 1)
        after = (workshop.PROVIDER, workshop.MODEL, workshop.SUBQ_MODEL)
        self.assertEqual(before, after)
        self.assertTrue(rows[0]["ok"])
        self.assertEqual(rows[0]["items"], 1)
        self.assertFalse(rows[1]["ok"])
        self.assertIn("Ogiltigt kort", rows[1]["error"])

    def test_summary_counts_and_render(self):
        rows = [
            {"case": "T", "provider": "ollama", "model": "m", "repeat": 1, "step": "cards",
             "ok": True, "items": 3, "seconds": 2.0, "usd": 0.0, "input": 0, "output": 0},
            {"case": "T", "provider": "ollama", "model": "m", "repeat": 1, "step": "cards",
             "ok": False, "items": 0, "seconds": 4.0, "usd": 0.01, "input": 10, "output": 20,
             "error": "ValueError: Avbrutet modellsvar."},
        ]
        group, = e.summarize(rows)
        self.assertEqual((group["ok"], group["steps"]), (1, 2))
        self.assertEqual(group["seconds"], 6.0)
        self.assertEqual(group["usd"], 0.01)
        text = e.render(rows)
        self.assertIn("| T | ollama | m | 1/2 | 6.0 |", text)
        self.assertIn("Avbrutet modellsvar", text)


if __name__ == "__main__":
    unittest.main()
