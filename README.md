# Follow

*Project pushback before risks become surprises.*

**What can go wrong when AI works exactly as intended?**

Follow challenges a project's proposed features and workflows before they are locked in or scaled. It builds scenarios about how the project could affect individuals, groups, organisations and society – now and over time – and turns them into concrete tests or design changes.

Technical behaviour can be checked separately by running code in a controlled environment. Follow asks the next question: what could that behaviour mean for people? It does not predict real-world outcomes, and it never proves impact by itself.

## Try it in a minute

No model, no account – Python 3 and the standard library only:

```sh
python3 tools/verify_setup.py
python3 -B pilot/scenarioworkshop/workshop.py --manual-demo
(cd pilot/scenarioworkshop && python3 -B -m unittest -v test_workshop)
```

The review cockpit is also local and dependency-free:

```sh
python3 serve.py --project .        # http://127.0.0.1:8765/
```

The intake, model prompts and brief follow the system locale: English unless it
is Swedish. Override with `--lang sv|en` or `FOLLOW_LANG`.

The demo replays a synthetic workshop with reviewed cards. Add `--interactive` to see the questions and supply edits as one JSON array; `DEMO.json` holds the four events that reproduce the reviewed demo.

## Review a real project

With a local model in [Ollama](https://ollama.com) (or SubQ via API):

```sh
python3 follow.py intake --out intake.md --name "My project"
# or draft it from an existing project folder (heuristic – review before use):
python3 follow.py intake --from ~/some/project --out intake.md --name "My project"
# answer with a status per question: DOK (documented), TEAM (claim), OKÄNT (unknown)
python3 follow.py review intake.md --model qwen3.5 --out brief.md
```

Bring in more material without losing provenance:

```sh
python3 follow.py ingest docs/PRIVACY.md --typ dok --kalla "https://github.com/luumlabs/aula/blob/e4fba0c/docs/PRIVACY.md"
```

See [docs/UNDERLAG.md](docs/UNDERLAG.md).

All projects, analyses and decisions stay on your computer: [docs/DATA.md](docs/DATA.md). The only thing that leaves is what the model needs for the task, sent to the provider you choose – or nothing, with your own local model (that is what fully local means).

For a full review, the recommended long-context model is SubQ Savant (`--provider subq`, or `auto` when `SUBQ_API_KEY` is set): [subq.ai](https://subq.ai/) · [model policy](docs/MODELLER.md).

A brief is one page: the decision it supports, the underlying material, scenario hypotheses (each a bisociation with a mechanism, effects over time and across affected layers, an indicator and what would refute it), the most important uncertainty, proposed tests, and an explicit risk decision per scenario – **fix**, **accept knowingly**, or **wait**. Low probability is never a reason to accept: severity outweighs likelihood, and a reason must name who is affected and whether it can be undone.

## Why it is different

- **A source line and a team claim are never the same kind of thing.** Documented material and what the team believes are kept apart, on purpose.
- **An objection stays open until a person closes it.** A model may raise one; it may not resolve it.
- **A finding is not a decision, and a decision is not evidence.** `Solved` requires a verified retest for that version and context; an override is recorded, not erased.
- **Scenarios may not invent numbers.** Every figure must be derivable from the material – the run is rejected otherwise.
- **Unknowns are output, not noise.** An unanswered question is listed as an open question, not filled with a guess.

A real review of a public project, with the intake, the brief and notes on what the run could and could not do: [Serenata de Amor](examples/serenata-de-amor/README.md).

## Walkthrough: a booking service
A property manager replaces manual bookings with app offers that expire if residents do not confirm within 24 hours. The team says residents can still call, so it asks Follow to drop the concern about people without the app. Follow leaves the objection open: **receiving a call is not the same as confirming the reservation.**

The proposed test gives two residents equivalent offers, one confirmed through the app and one by phone, and checks whether both get an actual reservation before the deadline. The team also proposes testing whether residents with irregular shifts receive fewer usable appointments even if the overall fill rate rises. Both are hypotheses and proposed tests, not observed outcomes.

## How project pushback works

1. **Describe the project and change.** What the feature or code is meant to do, its intended benefit, how it fits into work, who may be affected and what it depends on. Source records stay separate from team claims.
2. **Challenge the assumptions.** Explore different causal chains: indirect effects, unequal benefits or costs, failure conditions, effects that emerge over time. The team can correct the map and propose scenarios; analogies may suggest mechanisms but cannot prove them.
3. **Turn scenarios into checks.** Where possible, define a controlled test of code or system behaviour. Separately state what must be observed in real use. Specify comparisons, measures, uncertainties, and what result would change the design or decision.
4. **Keep findings distinct from decisions.** A verified problem can remain a `Known issue` even if an authorised decision-maker records a `Team override`. `Solved` requires a verified retest for the relevant version and context.
5. **Push back again when the project changes.** A material change should reopen affected findings, prompt relevant retests and bring new scenarios into scope while preserving the earlier decision. This is a product requirement, not a feature implemented in the prototype.

## Status

| Available now | Not yet available |
|---|---|
| Intake question battery with a status per answer (documented / team claim / unknown). | Repository or code inspection, and controlled execution of the project under review. |
| Model-assisted intake draft from a whole folder (`intake --from MAPP --ai`), with source and number checks. | Reliable draft quality – strict validation rejects more than it keeps. |
| Local review cockpit (`serve.py`): intake, runs, briefs, ledger and diff between reviews. | Multi-user or hosted deployment. |
| OpenCode profile with the Follow agent, commands and MCP server ([docs/OPENCODE.md](docs/OPENCODE.md)); Codex MCP setup ([docs/CODEX.md](docs/CODEX.md)). | |
| End-to-end scenario workshop with a local Ollama model or SubQ via API, logged with measured times in `data/matprotokoll.csv`. | Reliable scenario quality across models – output is model-dependent and reviewed by a human. |
| Validation that separates sources from claims, rejects invented numbers and keeps objections open. | Automated monitoring and retest scheduling. |
| One-page decision brief with an explicit risk decision per scenario. | Customer validation or evidence of real-world impact. |
| A documented model for versioned findings, evidence and human decisions. | |

The test material is synthetic. Demo output fields: `frågor` (questions), `karta_före` / `karta_efter` (map before / after), `kort_före` / `kort_efter` (cards before / after) and `råa_anrop` (raw model calls, empty in manual mode). Fixture text and terminal output are in Swedish.

## Research notes and original records

English is the entry point. The linked working documents and original experimental records remain in Swedish.

- [Method (English)](docs/METHOD.md) · [Product requirements](KRAV_FRAN_TJANSTEBESKRIVNING.md) · [Product outline](PRODUKT.md) · [Pilot plan](PLAN.md) · [Market research](research/MARKNAD.md)
- [Scenario examples](SCENARIOEXEMPEL.md) · [Findings, decisions and retests](TICKETS_OCH_OMPROV.md)
- [Workshop rules](SCENARIOWORKSHOP.md) · [Workshop results](pilot/scenarioworkshop/RESULTAT.md) · [Nous comparison](pilot/nous-ablation/RESULTAT.md)
- [Meeting-note experiment](pilot/forsta-prov/RESULTAT.md) · [Confirmation checks](pilot/bekraftelseprov/RESULTAT.md)

Do not add customer records, recordings, personal data or secrets. **Follow** is a working name and has not been cleared as a trademark.
