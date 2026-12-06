# Modelljämförelse – Aula #98

Samma intake (`intake.md`), samma tre steg, en körning per modell.
Maskinell sammanställning från `eval_models.py`; kvalitetsbedömningen är
mänsklig (`INFERENCE`).

## Struktur (från harnessen)

| Modell | Steg OK | Tid (s) | In/ut-tokens | Kostnad (USD) |
|---|---|---|---|---|
| `qwen3.5` (Ollama, lokal) | 3/3 | 52.3 | ej rapporterat | 0 |
| `subq-savant-1.4` (SubQ) | 3/3 | 204.6 | 3 220 / 23 965 | 0.0123 |

Rådata: [eval-ollama-qwen35.md](eval-ollama-qwen35.md) och
[eval-subq-savant.md](eval-subq-savant.md).

## Kvalitet (mänsklig bedömning)

Båda briefarna är metodmässigt korrekta: scenarier märkta som hypoteser,
okända frågor bevarade, ingen påhittad källa. Skillnaden ligger i innehållet:

- Savant knyter varje scenario till namngivna drabbade (medstudenter, lärare)
  och skiljer tydligt mellan vem som bär kostnaden och vem som får nyttan.
- Savant formulerar A/B-motprov ("moln-GPU jämfört med lokal modell för samma
  uppgift") med mätbara trösklar; qwen ger jämförelser som blandar enheter
  ("antal studenter jämfört med mängd data").
- Savants pre-mortem är sammanhängande orsakskedjor; qwens andra post föreslår
  ett test som motsäger själva funktionen.
- qwen är ungefär fyra gånger snabbare, men kostnaden för Savant är 1,2 cent
  per granskning och tidsskillnaden är några minuter.

Slutsats: för en slutlig brief är Savant värd det. Lokal modell duger för
utkast och för att testa kedjan, inte för det som ska levereras.
