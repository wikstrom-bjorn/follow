import unittest

from follow import build_state, parse_intake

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


if __name__ == "__main__":
    unittest.main()
