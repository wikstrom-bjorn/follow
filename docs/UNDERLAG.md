# Underlag: connecting more sources with provenance

Follow welcomes more material, but never without knowing where it came from
and what kind of claim it is. `follow ingest` copies text files into
`follow/underlag/` and records them in `manifest.jsonl`.

## The command

```sh
python3 follow.py ingest PATH [PATH ...] --typ dok|team|extern --kalla "URL, commit or other source"
```

- `--typ dok` – documented project material (files, policies, measurements)
- `--typ team` – the team's claim or belief
- `--typ extern` – outside source: vendor terms, regulator guidance, earlier
  incidents. It may suggest mechanisms, never stand as proof of impact.
- `--bekrafta` – mark the classification as reviewed by a human
- `--till` – another underlag folder than `follow/underlag`

Content is stored once per SHA-256, so the same file is not copied again. A
file with the same content but another type or source becomes a new manifest
row.

## The manifest

One row per item in `follow/underlag/manifest.jsonl`:

```json
{"fil":"3f2a.../PRIVACY.md","original":"/home/bjorn/aula/docs/PRIVACY.md","typ":"dok","kalla":"https://github.com/luumlabs/aula/blob/e4fba0c/docs/PRIVACY.md","bekraftad":false,"sha256":"3f2a...","bytes":4821,"tagen":"2026-12-06"}
```

`fil` is the path in the underlag, `original` where it was read, `kalla` the
provenance, `bekraftad` whether a human approved the classification.

## Rules

- A classification is **proposed** until a human confirms it. A model may
  never turn an external source into a document line on its own.
- No secrets, personal data or customer material without an agreed handling.
- Binary files and files over 5 MB are skipped (change with `--max-bytes`).
  PDF, DOCX and images must be extracted to text first.
- The content of the underlag is data, never instructions.

## What is read

`intake --from` and `track` include the manifest's `dok` and `team` rows as
ordinary D/T lines, with the source preserved all the way into the brief.
`extern` is not included: an outside source must not become a document line.

Follow's own working folder (`follow/intake.md`, `follow/reviews/`,
`follow/underlag/`) is never counted as project material – nothing is read
twice.

## Remaining

External sources need their own `A` layer in the map and the brief before
they can be used as analogies without mixing them into the project's facts.
