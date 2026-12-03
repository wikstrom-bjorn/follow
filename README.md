# Follow
*AI review before and after launch.*

**What can go wrong when AI works exactly as intended?** Follow is a research prototype for reviewing how an AI product affects people, organisations and society as it changes or scales. It helps teams surface assumptions, explore unintended consequences and design tests that could change a rollout decision.

## Status

| Available now | Not yet available |
|---|---|
| A local workshop demo with synthetic inputs and manually reviewed scenario cards. | Reliable automatic scenario generation. The local model runs were blocked before export. |
| Checks that separate source records from team claims, preserve corrections and keep objections open. | Automated monitoring and retest scheduling. |
| A documented model for versioned findings, evidence and human decisions. | Customer validation or evidence of real-world impact. |

## Run the local demo

From the repository root, using Python 3 and the standard library only:

```sh
python3 tools/verify_setup.py
python3 -B pilot/scenarioworkshop/workshop.py --manual-demo
(cd pilot/scenarioworkshop && python3 -B -m unittest -v test_workshop)
```

The demo does not call a model or require an account. It replays a synthetic workshop using reviewed cards. Add `--interactive` to see the questions and provide edits as a single JSON array. To reproduce the reviewed demo in interactive mode, use the four events in [DEMO.json](pilot/scenarioworkshop/DEMO.json). The fixture text and terminal output are in Swedish; the walkthrough below explains the result in English.

## Walkthrough: a booking service

A property manager replaces manual bookings with app offers that expire if residents do not confirm within 24 hours. The team says residents can still call, so it asks Follow to drop the concern about people without the app. Follow leaves the objection open: **receiving a call is not the same as confirming the reservation.**

The proposed test gives two residents equivalent offers, one confirmed through the app and one by phone, and checks whether both get an actual reservation before the deadline. The team also proposes testing whether residents with irregular shifts receive fewer usable appointments even if the overall fill rate rises. Both are hypotheses and proposed tests, not observed outcomes.

## How reviews work

1. **Map the current version.** Record the intended benefit, current workflow, decision, affected groups and dependencies. Keep source records separate from team claims.
2. **Challenge assumptions.** The team can correct the map and propose scenarios. Follow examines who benefits, who bears the cost and which effects might only appear after rollout. Analogies can suggest a mechanism but cannot prove it.
3. **Propose a test.** Specify the comparison, measure and result that would change the decision. Record missing evidence rather than filling gaps with guesses.
4. **Separate findings from decisions.** A verified problem can remain a `Known issue` even if an authorised decision-maker records a `Team override`. `Solved` requires a verified retest for the relevant version and context.
5. **Reopen the review when conditions change.** A material change should reopen affected findings, prompt retests and bring new scenarios into scope. Preserve the earlier decision. This is a product requirement, not a feature implemented in the prototype.

Demo output fields: `frågor` (questions), `karta_före` / `karta_efter` (map before / after), `kort_före` / `kort_efter` (cards before / after), and `råa_anrop` (raw model calls, empty in manual mode).

## Research notes and original records

English is the entry point. The linked working documents and original experimental records remain in Swedish.

- [Product requirements](KRAV_FRAN_TJANSTEBESKRIVNING.md) · [Product outline](PRODUKT.md) · [Pilot plan](PLAN.md) · [Market research](research/MARKNAD.md)
- [Scenario examples](SCENARIOEXEMPEL.md) · [Findings, decisions and retests](TICKETS_OCH_OMPROV.md)
- [Workshop rules](SCENARIOWORKSHOP.md) · [Workshop results](pilot/scenarioworkshop/RESULTAT.md) · [Nous comparison](pilot/nous-ablation/RESULTAT.md)
- [Meeting-note experiment](pilot/forsta-prov/RESULTAT.md) · [Confirmation checks](pilot/bekraftelseprov/RESULTAT.md)

The test material is synthetic. Do not add customer records, recordings, personal data or secrets. **Follow** is a working name and has not been cleared as a trademark.
