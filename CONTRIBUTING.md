# Contributing

Follow is a research prototype. The most useful contributions make a claim
easier to check – not the system bigger.

## Run it

```sh
python3 tools/verify_setup.py
python3 -B -m unittest -q test_follow
(cd pilot/scenarioworkshop && python3 -B -m unittest -q test_workshop test_brief)
```

Python 3 and the standard library only. A model is needed only for the live
workshop (`follow.py intake` / `follow.py review`), via Ollama or SubQ.

## What helps

- **A case.** A real (anonymised) or clearly synthetic project where the
  review found something a team had missed – or missed something obvious.
  Add it under `examples/` with the intake, the brief and what was wrong.
- **A falsifiable criticism.** Where does the reasoning break? Which status
  could be wrong, and how would we see it?
- **A repair of this repository's own claims.** If a statement here is not
  supported by a file, say which and what the file actually says.
- **English translations of the method documents** that still exist only in
  Swedish, when they are the entry point for a new reader.

## What does not help (yet)

- New features without a case that needs them.
- Making a scenario look more certain than it is: cards are hypotheses, and a
  model may never mark them as tested or decided.
- Closing an objection without a person and a reason.

## Rules

- No invented citations, numbers or results. A number in a scenario must be
  derivable from the material, or it is rejected by the run.
- Keep sources and team claims separate.
- Never send customer records, recordings, personal data or secrets.

## Licence

MIT. By contributing you agree your contribution is licensed under the same terms.
