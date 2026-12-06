import unittest
from unittest import mock

from brief import build

RESULT = {
    "modell": "testmodell",
    "generator": "test",
    "frågor": [{"topic": "förbisedd grupp", "question": "Vad händer utan app?"}],
    "karta_före": {
        "version": "V2-test",
        "case": "Kan V2 breddas?",
        "sources": [{"id": "D1", "text": "Dokumenterad rad."}],
        "team": [{"id": "T1", "text": "Vi tror att alla har appen."}],
        "events": [],
    },
    "karta_efter": {
        "version": "V2-test",
        "case": "Kan V2 breddas?",
        "sources": [{"id": "D1", "text": "Dokumenterad rad."}],
        "team": [{"id": "T1", "text": "Vi tror att alla har appen.", "replaced_by": "E1"}],
        "events": [
            {"id": "E1", "kind": "correct", "text": "Rättad uppgift.", "refs": ["D1"]},
            {"id": "E2", "kind": "dispute", "text": "Telefon går att använda.", "refs": ["D1"],
             "reason": "Teamet uppger det.", "review": "öppen"},
        ],
    },
    "kort_efter": [
        {"title": "Bortfall", "assumption": "Alla har appen.", "effect": "Vissa tappar tider.",
         "benefit": "Frigjord tid.", "test": "A mot B, andel bekräftade.", "decision": "Pausa om A är sämre.",
         "paradox": "Fyllda tider ökar medan familjer återkommer.",
         "kostnadsbarare": "Familjerna bär kostnaden, förvaltningen får nyttan.",
         "bikosiation": "Avsedd användning mot undantag: appen antas nå alla.",
         "mekanism": "Erbjudandet kräver en kanal som inte alla har.",
         "tid_nara": "Missade svar syns direkt.", "tid_lang": "Familjerna slutar lita på erbjudandet.",
         "direkt": "Boende utan app.", "indirekt": "Anhöriga som ringer.",
         "tredje_part": "Receptionen.", "samhalle": "Förtroendet för förvaltningen.",
         "indikator": "Andel erbjudanden som bekräftas per kanal.",
         "motbevis": "Lika hög andel bekräftade utan app.",
         "konfidens": "medel", "reversibel": "delvis",
         "refs": ["D1"], "team_link": "E1"},
    ],
    "obduktion": [
        {"orsak": "Måttet förbättrades medan kvaliteten sjönk.",
         "drabbad": "Boende utan app.", "tidig_signal": "Fler överklaganden.",
         "test": "Jämför andel bekräftade per kanal."},
    ],
}


class BriefChecks(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.dict("os.environ", {"FOLLOW_LANG": "sv"})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.brief = build(RESULT)

    def test_sources_and_team_are_present_with_ids(self):
        self.assertIn("**D1** – Dokumenterad rad.", self.brief)
        self.assertIn("**T1** – Vi tror att alla har appen.", self.brief)

    def test_dispute_stays_open(self):
        self.assertIn("öppen invändning", self.brief)

    def test_cards_are_hypotheses_never_facts(self):
        self.assertIn("HYPOTES, ej verifierad", self.brief)
        self.assertNotIn("| testat |", self.brief)
        self.assertNotIn("| beslutat |", self.brief)

    def test_decision_owner_is_left_for_a_human(self):
        self.assertIn("Ansvarig beslutsägare: ______", self.brief)

    def test_open_questions_and_tests_are_carried(self):
        self.assertIn("Vad händer utan app?", self.brief)
        self.assertIn("A mot B, andel bekräftade.", self.brief)

    def test_no_model_claim_of_verified_effect(self):
        for word in ("bevisat", "verifierat:", "säkerställt"):
            self.assertNotIn(word, self.brief.lower())

    def test_paradox_is_rendered(self):
        self.assertIn("Fyllda tider ökar medan familjer återkommer.", self.brief)

    def test_bisociation_indicator_and_counter_evidence_are_rendered(self):
        self.assertIn("- Bisociation: Avsedd användning mot undantag", self.brief)
        self.assertIn("- Indikator: Andel erbjudanden som bekräftas per kanal.", self.brief)
        self.assertIn("- Motbevis: Lika hög andel bekräftade utan app.", self.brief)
        self.assertIn("Indikatorer att följa upp", self.brief)
        self.assertIn("- Konfidens: medel · Reversibel: delvis", self.brief)

    def test_english_brief_keeps_the_same_guarantees(self):
        with mock.patch.dict("os.environ", {"FOLLOW_LANG": "en"}):
            brief = build(RESULT)
        self.assertIn("# Review brief", brief)
        self.assertIn("HYPOTHESIS, not verified", brief)
        self.assertIn("Counter-evidence:", brief)
        self.assertIn("Risk decisions", brief)
        self.assertIn("Accountable decision owner", brief)
        self.assertNotIn("| tested |", brief)

    def test_cost_bearer_is_rendered(self):
        self.assertIn("Familjerna bär kostnaden, förvaltningen får nyttan.", self.brief)

    def test_no_events_says_no_changes(self):
        result = {**RESULT, "karta_efter": {**RESULT["karta_efter"], "events": []}}
        self.assertIn("- Inga ändringar.", build(result))
        self.assertNotIn("- Inga ändringar.", self.brief)

    def test_premortem_is_rendered_as_hypothesis(self):
        self.assertIn("Obduktion (pre-mortem)", self.brief)
        self.assertIn("Måttet förbättrades medan kvaliteten sjönk.", self.brief)
        self.assertIn("Boende utan app.", self.brief)

    def test_every_scenario_gets_an_explicit_risk_decision_row(self):
        self.assertIn("| K1 Bortfall |", self.brief)
        for allowed in ("åtgärda", "acceptera medvetet", "väntar"):
            self.assertIn(allowed, self.brief)
        self.assertIn("Låg sannolikhet är inte skäl att acceptera", self.brief)


if __name__ == "__main__":
    unittest.main()
