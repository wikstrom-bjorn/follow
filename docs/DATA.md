# Data: what stays, what leaves

Short version: **all project material, analyses and decisions stay with the
customer.** The only thing that leaves the computer is what the model needs
for the task, sent to the provider the customer chooses – or nothing, with a
local model.

## What stays

- `follow/intake.md`, `follow/reviews/`, `follow/ledger.md`
- `follow/underlag/` with copies, `manifest.jsonl` and SHA-256 hashes
- Every brief, PDF and decision
- No Follow account, no Follow server, no telemetry or analytics

The material is ordinary files. It can be read, exported and deleted with the
system's own tools; delete the folder and it is gone locally.

## What temporarily leaves

| Mode | What leaves the computer |
| --- | --- |
| Own local model (Ollama etc.) | Nothing – fully local |
| SubQ API | The prompt: the intake material and the text parts the task needs |
| Hosted SaaS (future) | The material also reaches Follow's server – a different promise, needs its own agreement |

**Fully local means your own local model.** A review through the SubQ API is
not fully local, even if every file stays on your computer.

Only what each task needs is sent. The whole project folder is never sent
automatically, and the underlag manifest is not sent as such.

## What has to be agreed, not assumed

What the model provider does with data after the call – retention, logging,
training – is **UNKNOWN** until it is in the customer's agreement. SubQ offers
ZDR and private deployment through its enterprise route; that must be
documented per customer.

## The wording we use

> All projects, analyses and decisions stay on your computer. The only thing
> that leaves is what the model needs for the task, sent to the provider you
> choose – or nothing, with your own local model.

That is *local-first*, not *everything local*. The difference should be
stated, not blurred.
