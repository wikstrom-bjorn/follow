# Method

Follow reviews a project that introduces AI or automates a workflow. It asks what
could go wrong **when the system works exactly as intended**, and produces a one-page
brief that keeps four things apart: what a source says, what the team claims, what is
hypothesised, and what has been decided.

The method is ICM-shaped: a sequential workflow, plain files as state, a human
check between every step. The model is replaceable; the structure is not.

## The four statuses

| Status | Meaning | Who may set it |
|---|---|---|
| `DOK` | Documented in a source (file, contract, measurement) | A person, from a source |
| `TEAM` | The team's claim or belief, without documentation | A person |
| `OKÄNT` | Nobody knows, or nothing has been tested | Default for an empty answer |
| `hypotes, ej verifierad` | A model-generated scenario | The model – never anything stronger |

A scenario can never become `testat` or `beslutat` by itself. Only an observed test
outcome with preserved evidence can be `testat`; only a person can decide.

## The loop

1. **Intake.** A battery of questions about the product: who it is for, who is
   affected without using it, data, deployment, dependencies, the human in the loop,
   failure and recovery, responsibility, scale, and what lies outside the system.
   Each answer carries a status. An unanswered question stays `OKÄNT` – it is never
   filled in by a guess. `follow.py intake --from <folder>` can draft answers from a
   project's documents, with a source per line; a person reviews the draft.

2. **Map.** Answers become a map: documented material as locked source lines (`D1…`),
   team statements as claims (`T1…`), edits as events (`E1…`). A correction may never
   overwrite a document line; an objection stays open until a person closes it.

3. **Questions.** The model proposes follow-up questions about groups that were
   missed, how the fallback actually works in this version, and what is not measured.

4. **Scenarios.** Each scenario is a hypothesis with a source-bound assumption, a
   possible effect on named groups, who benefits, a test that compares A with B and
   says what is measured, a decision threshold, a **paradox** (which metric improves
   while the harm grows), and a **cost bearer** (who pays, and do they get the benefit).

5. **Pre-mortem.** Assume the project already failed two years after launch. Write
   the post-mortem now: cause chain, who was hit, the early signal that was missed,
   and the test that would have caught it.

6. **Brief.** One page: the decision it supports, the underlying material, the
   scenario hypotheses, the most important uncertainty, proposed tests, an explicit
   risk decision per scenario (**fix**, **accept knowingly**, **wait**), and what
   reopens the review.

7. **Retest when conditions change.** A material change reopens affected findings.
   This is a product requirement; the prototype keeps earlier decisions in files.

## What the code enforces

- `refs` may only point at locked document lines; team claims and events go in `team_link`.
- Every number in a scenario's text fields must exist in the material – otherwise the run is rejected and the model gets the error back once.
- A dispute stays `öppen`; the model cannot mark it solved.
- Cards are checked for completeness before anything is written to the brief.
- A model answer that was cut off (`done_reason != stop`) is rejected, never used.

## What it is not

- Not a code audit: it does not inspect or execute the project's code.
- Not a certification, and not a legal assessment – it makes no GDPR or AI Act
  classification.
- Not proof of impact: scenarios are hypotheses, and the brief says so.

## Running it

```sh
python3 tools/verify_setup.py
python3 -B pilot/scenarioworkshop/workshop.py --manual-demo    # no model needed
python3 follow.py intake --out intake.md --name "My project"
python3 follow.py review intake.md --model qwen3.5 --out brief.md
```

## Further reading (originals in Swedish)

- [Product outline](../PRODUKT.md) · [Product requirements](../KRAV_FRAN_TJANSTEBESKRIVNING.md)
- [Pilot plan](../PLAN.md) · [Market research](../research/MARKNAD.md)
- [Findings, decisions and retests](../TICKETS_OCH_OMPROV.md)
- [Workshop rules](../SCENARIOWORKSHOP.md) · [Scenario examples](../SCENARIOEXEMPEL.md)
