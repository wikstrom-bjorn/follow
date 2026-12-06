import copy
import unittest
from unittest import mock

import workshop
from workshop import apply, checked_cards


class WorkshopChecks(unittest.TestCase):
    def setUp(self):
        self.base={"sources":[{"id":"D1","text":"Original."}],"team":[{"id":"T1","text":"Uppgift."}]}
        self.card={"title":"Test","refs":["D1"],"assumption":"Okänt","effect":"Möjlig följd","benefit":"Möjlig vinst","test":"Jämför A med B","decision":"Begränsa om A är sämre","paradox":"Måttet förbättras medan skadan ökar","kostnadsbarare":"Medborgaren bär kostnaden, teamet får nyttan","team_link":None,
                   "bikosiation":"Avsedd användning mot undantag: alla antas nås via appen",
                   "mekanism":"Erbjudandet kräver en kanal som inte alla har",
                   "tid_nara":"Missade svar syns direkt","tid_lang":"Familjerna slutar lita på erbjudandet",
                   "direkt":"Boende utan app","indirekt":"Anhöriga som ringer",
                   "tredje_part":"Receptionen","samhalle":"Förtroendet för förvaltningen",
                   "indikator":"Andel erbjudanden som bekräftas per kanal",
                   "motbevis":"Lika hög andel bekräftade utan app",
                   "konfidens":"medel","reversibel":"delvis"}

    def test_correct_team_preserves_history_and_sources(self):
        after=apply(self.base,[{"kind":"correct","target":"T1","text":"Ny uppgift","refs":["D1"]}])
        self.assertEqual(self.base["sources"],after["sources"])
        self.assertEqual(after["team"][0]["text"],"Uppgift.")
        self.assertEqual(after["team"][0]["replaced_by"],"E1")
        self.assertEqual(after["events"][0]["evidence_status"],"teamuppgift")

    def test_dispute_never_closes(self):
        record={"kind":"dispute","text":"Stryk risken","refs":["D1"],"reason":"Teamets invändning","review":"solved"}
        self.assertEqual(apply(self.base,[record])["events"][0]["review"],"öppen")
        record["reason"]=""
        with self.assertRaises(ValueError): apply(self.base,[record])

    def test_reject_document_overwrite(self):
        with self.assertRaises(ValueError): apply(self.base,[{"kind":"correct","target":"D1","text":"Nytt","refs":["D1"]}])

    def test_reject_unavailable_and_team_source_ids(self):
        for ref in ("D999","T1"):
            with self.subTest(ref=ref):
                c=copy.deepcopy(self.card); c["refs"]=[ref]
                with self.assertRaises(ValueError): checked_cards({"cards":[c]*3},self.base)

    def test_document_quotes_are_materialized_and_cards_remain_hypotheses(self):
        c=copy.deepcopy(self.card); c["team_link"]="T1"
        r=checked_cards({"cards":[c]*3},self.base)[0]
        self.assertEqual(r["quoted_document_lines"],{"D1":"Original."})
        self.assertEqual(r["team_report"],"Uppgift.")
        self.assertEqual(r["status"],"hypotes, ej verifierad")

    def test_reject_bad_enum_values(self):
        for key, value in (("konfidens", "säker"), ("reversibel", "kanske")):
            with self.subTest(key=key):
                c=copy.deepcopy(self.card); c[key]=value
                with self.assertRaises(ValueError): checked_cards({"cards":[c]*3},self.base)

    def test_number_substrings_do_not_count(self):
        base={"sources":[{"id":"D1","text":"Granskad 2026-12-03 med 1500 användare."}],"team":[]}
        for text in ("Pausa vid 3 användare.", "Pausa vid 150 användare.",
                     "Pausa vid 26 procent.", "Pausa vid 0 användare."):
            with self.subTest(text=text):
                c=copy.deepcopy(self.card); c["decision"]=text
                with self.assertRaises(ValueError): checked_cards({"cards":[c]*3},base)

    def test_thousands_separator_and_compound_words(self):
        base={"sources":[{"id":"D1","text":"1 500 användare och 23 ärenden."}],"team":[]}
        c=copy.deepcopy(self.card)
        c["decision"]="Pausa vid 1500 användare eller tjugotre ärenden."
        self.assertEqual(len(checked_cards({"cards":[c]*3},base)),3)

    def test_numbers_must_come_from_referenced_rows(self):
        base={"sources":[{"id":"D1","text":"Original."},{"id":"D2","text":"1500 användare."}],"team":[]}
        c=copy.deepcopy(self.card)
        c["decision"]="Pausa vid 1500 användare."
        with self.assertRaises(ValueError): checked_cards({"cards":[c]*3},base)

    def test_reject_numbers_that_cannot_be_derived(self):
        c=copy.deepcopy(self.card)
        c["decision"]="Pausa om andelen överstiger 5 %."
        with self.assertRaises(ValueError) as ctx:
            checked_cards({"cards":[c]*3},self.base)
        self.assertIn("5", str(ctx.exception))

    def test_allow_numbers_present_in_sources(self):
        base={"sources":[{"id":"D1","text":"Erbjudandet gäller i 24 timmar."}],"team":[]}
        c=copy.deepcopy(self.card); c["effect"]="Tiden på 24 timmar kan göra att svar uteblir."
        self.assertEqual(len(checked_cards({"cards":[c]*3},base)),3)

    def test_reject_number_words_with_units(self):
        c=copy.deepcopy(self.card)
        c["decision"]="Pausa om andelen överstiger noll under en vecka."
        with self.assertRaises(ValueError) as ctx:
            checked_cards({"cards":[c]*3},self.base)
        self.assertIn("en vecka", str(ctx.exception))

    def test_allow_number_words_present_in_sources(self):
        base={"sources":[{"id":"D1","text":"Erbjudandet gäller en vecka."}],"team":[]}
        c=copy.deepcopy(self.card); c["decision"]="Pausa om det inte svaras inom en vecka."
        self.assertEqual(len(checked_cards({"cards":[c]*3},base)),3)

    def test_id_references_are_not_numbers(self):
        c=copy.deepcopy(self.card)
        c["benefit"]="Se D16 för detaljer."
        self.assertEqual(len(checked_cards({"cards":[c]*3},self.base)),3)

    def test_idioms_are_not_numbers(self):
        c=copy.deepcopy(self.card)
        c["assumption"]="Körningen görs en gång per ärende."
        self.assertEqual(len(checked_cards({"cards":[c]*3},self.base)),3)

    def test_english_prompt_when_language_is_en(self):
        with mock.patch.dict("os.environ", {"FOLLOW_LANG": "en"}):
            with mock.patch.object(workshop, "call",
                                   return_value={"cards": [self.card] * 3}) as call:
                workshop.cards(self.base)
        prompt = call.call_args[0][0]
        self.assertIn("Review the product map", prompt)
        self.assertIn("bisociation", prompt)

    def test_unknown_provider_is_rejected(self):
        with mock.patch.object(workshop, "PROVIDER", "moln"):
            with self.assertRaises(ValueError) as ctx:
                workshop.call("x", {})
        self.assertIn("okänd leverantör", str(ctx.exception))

    def test_premortem_requires_three_complete_rows(self):
        with mock.patch.object(workshop, "call", return_value={"obduktion": [
            {"orsak": "En orsak", "drabbad": "En grupp", "tidig_signal": "En signal", "test": "Ett test"}
        ]}):
            with self.assertRaises(ValueError) as ctx:
                workshop.premortem(self.base)
        self.assertIn("tre obduktioner", str(ctx.exception))

    def test_premortem_rejects_ungrounded_numbers(self):
        rows = [
            {"orsak": "Orsak", "drabbad": "Drabbad", "tidig_signal": "Fler ärenden",
             "test": "Pausa efter 5 timmar"}
            for _ in range(3)
        ]
        with mock.patch.object(workshop, "call", return_value={"obduktion": rows}):
            with self.assertRaises(ValueError) as ctx:
                workshop.premortem(self.base)
        self.assertIn("5", str(ctx.exception))


if __name__=="__main__":
    unittest.main()
