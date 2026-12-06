# Externt eval-case: Aula – moln-GPU (issue #98)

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
aula/
  README.md            detta
  bjorn/               Björns körning med Follow
    intake.md          AI-utkast + mänskliga rättelser
    brief.md           beslutssida från Follow
    run.json           trace-id, modell, routing, begränsningar
    ANTECKNINGAR.md    mänsklig syntes av insikterna
  codex/               Codex tester och utvärderingar
    README.md          konvention för filer som läggs här
```

Varje körare ansvarar för sin egen undermapp. Ändra inte `bjorn/` från en
Codex-körning, och tvärtom.

## Märkning

- Allt modellgenererat är märkt i filen: `(AI-utkast, ej granskat)` i intake,
  `HYPOTES, ej verifierad` i briefen.
- I `ANTECKNINGAR.md` är mänskliga slutsatser märkta `INFERENCE`.
- Modell och routing står i `run.json` och i briefens huvud.
