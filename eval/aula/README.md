# Eval-case: Aula – moln-GPU (issue #98)

Ett verkligt öppen källkodsprojekt som Follow testas mot, inte ett syntetiskt
exempel. Målet är att leverera användbar pushback till Aulas utveckling och att
mäta Follows kvalitet över modeller.

## Underlaget

- Repo: <https://github.com/luumlabs/aula> – klonat 2026-12-06
- Commit: `e4fba0c` ("Prepare Aula 0.2.11 release"), version 0.2.11
- Frågan: [issue #98, "Feature Request: Cloud GPU Integration (VRAMfarm) for
  Users Without Powerful GPUs"](https://github.com/luumlabs/aula/issues/98)
- Licens: AGPL-3.0. Bara läst; ingen kod härifrån är kopierad in i Follow.

Issue #98 är ett **förslag**, inte implementerad funktion. Det är ingen belägg
för att Aula redan skickar kursmaterial till en molntjänst. Aula beskriver
stöd för lokala modeller och att appen inte kräver konto eller spårning i sin
README.

## Struktur

```
eval/aula/
  README.md
  bjorn/                        Follow-körningar
    intake.md                   AI-utkast + mänskliga rättelser
    brief.md                    beslutssida, qwen3.5
    brief-savant.md             beslutssida, subq-savant-1.4
    eval-*.md                   harnessens råa jämförelsetabeller
    MODELLJAMFORELSE.md         struktur + mänsklig kvalitetsbedömning
    run.json                    trace-id, modell, routing, begränsningar
    ANTECKNINGAR.md             mänsklig syntes (INFERENCE)
  codex/                        Codex tester och utvärdering
    codex-intake.md             källgranskad intake
    codex-run-fixture.py        kör kedjan med handskrivna svar (ingen modell)
    codex-brief-fixture.md
    codex-kallor.md             källregister
    codex-jamforelsebaseline.md jämförelsegrund för SubQ
    codex-same-intake-brief.md Codex/GPT-6-svar på samma intake som Qwen/SubQ
    codex-same-intake-trace.json trace, intake-hash och routing
    codex-same-intake-response.json strukturerat Codex-svar
    codex-resultat-FOLLOW-AULA-2026-12-06-01.md
```

Varje körare äger sin undermapp. Ändra inte `bjorn/` från en Codex-körning,
och tvärtom.

## Körningar och märkning

| Körare | Id | Modell | Routing |
|---|---|---|---|
| Björn | `follow-aula-20261206-qwen35-01` | `qwen3.5` (Ollama) | questions, cards, premortem – alla till samma lokala modell; ingen Snap/Savant |
| Björn | `follow-aula-20261206-qwen35-02` | `qwen3.5` (Ollama) | harness-körning |
| Björn | `follow-aula-20261206-savant-01` | `subq-savant-1.4` | harness-körning, samma modell för alla steg |
| Björn | `follow-aula-20261206-savant-02` | `subq-savant-1.4` | brief med Savant |
| Codex-fixture | `CODEX-FOLLOW-AULA-2026-12-06-01` | handskriven fixture | bredare 9-DOK-intake; ingen model provider |
| Codex-samma-intake | `CODEX-FOLLOW-AULA-2026-12-06-02` | Codex/GPT-6 direct response | exakt Qwen/SubQ-intake; ingen Follow provider/API |

Kvaliteten skiljer sig trots att strukturen är lika: se
[bjorn/MODELLJAMFORELSE.md](bjorn/MODELLJAMFORELSE.md).

Mer detalj: [bjorn/run.json](bjorn/run.json) och
[codex/codex-resultat-FOLLOW-AULA-2026-12-06-01.md](codex/codex-resultat-FOLLOW-AULA-2026-12-06-01.md) och
[codex/codex-jamforelsebaseline.md](codex/codex-jamforelsebaseline.md).

Märkning: modellgenererat är märkt i filen (`AI-utkast, ej granskat`,
`HYPOTES, ej verifierad`), mänskliga slutsatser som `INFERENCE`, och Codex
skiljer `FACT` från antaganden i sin resultatfil.

## Köra

```sh
python3 eval_models.py --case eval/aula/bjorn/intake.md --provider ollama --model qwen3.5
python3 -B -m unittest test_eval_aula
```

Den andra kör den handskrivna fixturen och kontrollerar att briefen är
deterministisk och behåller metodens regler – inget modellanrop.
