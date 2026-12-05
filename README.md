# Follow
*Project pushback before risks become surprises.*

**What might this project fail to anticipate?** Follow is a research prototype for challenging a project's proposed features, workflows and code before they are locked in or scaled. Its intended workflow is to build scenarios about how the project could affect individuals, groups, organisations and society, now and over time, then help teams turn those scenarios into concrete tests or design changes.

Code can be run in a controlled test environment to check technical behavior. Scenario analysis asks what that behavior could mean for people and society; it does not predict real-world outcomes or prove impact by itself. The current prototype uses synthetic workshop material: it does not inspect or execute a project's code.

## Status

| Available now | Not yet available |
|---|---|
| A local workshop demo with synthetic inputs and manually reviewed scenario cards. | Reliable automatic scenario generation. The local model runs were blocked before export. |
| Checks that separate source records from team claims, preserve corrections and keep objections open. | Automated monitoring and retest scheduling. |
| A documented method for connecting scenarios to proposed tests and project decisions. | Repository/code inspection or controlled execution of project code. |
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

## How project pushback works

1. **Describe the project and change.** Record what the feature or code is meant to do, its intended benefit, how it fits into work, who may be affected and what it depends on. Keep source records separate from team claims.
2. **Challenge the assumptions.** Explore different causal chains, including indirect effects, unequal benefits or costs, failure conditions and effects that may emerge over time. The team can correct the map and propose scenarios; analogies can suggest mechanisms but cannot prove them.
3. **Turn scenarios into checks.** Where possible, define a controlled test of code or system behavior. Separately state what must be observed in real use to assess effects on people. Specify comparisons, measures, uncertainties and what result would change the design or decision.
4. **Keep findings distinct from decisions.** A verified problem can remain a `Known issue` even if an authorised decision-maker records a `Team override`. `Solved` requires a verified retest for the relevant version and context.
5. **Push back again when the project changes.** A material change should reopen affected findings, prompt relevant retests and bring new scenarios into scope. Preserve the earlier decision. This is a product requirement, not a feature implemented in the prototype.

Demo output fields: `frågor` (questions), `karta_före` / `karta_efter` (map before / after), `kort_före` / `kort_efter` (cards before / after), and `råa_anrop` (raw model calls, empty in manual mode).

## Research notes and original records

English is the entry point. The linked working documents and original experimental records remain in Swedish.

- [Product requirements](KRAV_FRAN_TJANSTEBESKRIVNING.md) · [Product outline](PRODUKT.md) · [Pilot plan](PLAN.md) · [Market research](research/MARKNAD.md)
- [Scenario examples](SCENARIOEXEMPEL.md) · [Findings, decisions and retests](TICKETS_OCH_OMPROV.md)
- [Workshop rules](SCENARIOWORKSHOP.md) · [Workshop results](pilot/scenarioworkshop/RESULTAT.md) · [Nous comparison](pilot/nous-ablation/RESULTAT.md)
- [Meeting-note experiment](pilot/forsta-prov/RESULTAT.md) · [Confirmation checks](pilot/bekraftelseprov/RESULTAT.md)

The test material is synthetic. Do not add customer records, recordings, personal data or secrets. **Follow** is a working name and has not been cleared as a trademark.
