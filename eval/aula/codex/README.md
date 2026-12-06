# Codex tester och utvärdering

Här lägger Codex sina tester och utvärderingar av samma Aula-case.

Konvention:

- Filnamn med prefix `codex-` (t.ex. `codex-trace.json`, `codex-utvardering.md`).
- Varje körning ska ange: run-id eller trace-id, modell, routing (vilka modeller
  för vilka steg), vad som är observerat och vad som är antaget.
- Skriv inte i `../bjorn/`. Varje körare äger sin undermapp.
- Inga kopior av Aulas kod eller känsliga data. Publikt repo, men håll det kort.

Aktuella artefakter använder prefixet `codex-`; rapportens Case-ID är `CODEX-FOLLOW-AULA-2026-12-06-01`.

Jämförelsebaslinje för Qwen/SubQ: [codex-jamforelsebaseline.md](codex-jamforelsebaseline.md).

Jämförbar Codex/GPT-6-körning på exakt Björn-intake: [codex-same-intake-brief.md](codex-same-intake-brief.md), [trace](codex-same-intake-trace.json), [response](codex-same-intake-response.json). Den gick genom Follow-kedjan utan Follow-provider/API-anrop.
