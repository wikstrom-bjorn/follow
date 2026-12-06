# Models: what Follow uses and why

Follow is provider-agnostic, but not indifferent. Scenario quality depends on
the model, and the choice must be visible – never a silent fallback to
something weaker.

## The default

`provider = "auto"` is used by the agent profiles (OpenCode, Codex) and picks:

- **SubQ `subq-savant-1.4`** when `SUBQ_API_KEY` is in the environment.
- **A local Ollama model** otherwise.

The brief header shows which model was actually used. A human still owns the
recommendation and the decision.

## Why SubQ for a real review

- **Long context.** The whole intake, the material and earlier briefs can sit
  in one request instead of being summarised away.
- **Low cost.** Savant 1.4: $0.10 / $0.50 / $0.01 per 1M (input / output /
  cached input), 2026-12-02. The Aula case: 3,220 input and 23,965 output
  tokens over three steps = **$0.0123**.
- **Traceability.** The model name is written into the brief, so a review can
  be reproduced or reopened.

`SubQ Snap` is a decision model for routing, ranking and classification. It is
not wired into Follow yet; today every step goes to the same model.

## When a local model is right

- Material that must not leave the computer or the organisation.
- Drafts, pipeline tests and development without a network.

A local model is faster and free but produces noticeably vaguer scenarios. Do
not use it silently for a final brief: say that it is a local model and that
precision is lower.

## Rules

- Pin the model per Follow version and run `eval_models.py` before switching.
  Compare the same intake and steps, not just a feeling.
- Keys live in the environment (`~/Work/.env`, `chmod 600`), never in the repo.
- Only what the task needs is sent to the provider; with a local model nothing
  leaves the computer.
- Data residency, storage and deletion must be agreed before customer material
  is sent to an external model – regardless of provider.

## Links

- <https://subq.ai/> – Subquadratic, Savant and Snap
- <https://docs.subq.ai> – API and integration
- <https://console.subq.ai> – API key

This is Follow's recommendation, not a partnership or an endorsement from
Subquadratic. Prices and model names can change; check them with the provider.
