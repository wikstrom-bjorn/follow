# Källregister — Aula cloud GPU

**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-01`  
**Kontrollerat:** 2026-12-06
**Källversion:** Aula `0.2.11`, commit `e4fba0c` (enligt Björns befintliga `run.json`). README och privacy policy kontrollerades mot den pinnade commiten.  
**Avgränsning:** offentliga README-, policy- och issue-texter. Ingen kodgranskning och ingen kontakt med underhållarna.

## Källor

- [Aula README](https://github.com/luumlabs/aula/blob/e4fba0c/README.md) — beskriver Aula som studieapp, kursmaterial, lokala modeller och val av AI-leverantör. README säger också att Aula är i tidig åtkomst.
- [Aula privacy policy](https://github.com/luumlabs/aula/blob/e4fba0c/docs/PRIVACY.md) — beskriver lokal lagring och att det som AI behöver för en uppgift skickas till användarens valda AI-leverantör. Policyn gäller beskriven produkt, inte en framtida cloud GPU-integration.
- [Issue #98: Cloud GPU Integration (VRAMfarm)](https://github.com/luumlabs/aula/issues/98) — öppet användarförslag om fjärr-GPU, instanshantering, modellval och synlig timkostnad. Detta är inte belägg för att förslaget godkänts eller planeras av projektet.
- [Kommentar på issue #98](https://github.com/luumlabs/aula/issues/98#issuecomment-7324746127) — samma förslagsställare säger att VRAMfarm kan ersättas av en tjänst som är enklare att sätta upp.
- [Issue #96: LM Studio for modest GPU setups](https://github.com/luumlabs/aula/issues/96) — öppet användarförslag om mindre belastning, lättare promptar och sekventiella anrop för mindre lokala modeller. Det ger en alternativ förändringsidé, inte en beslutad projektplan.

## Proveniensgräns

Issues återger förslagsställarens behov och förslag; de är inte teamuppgifter eller produktkrav. README och policyn är projektets egna dokument, men beskriver inte hur en framtida remote-GPU-väg skulle fungera. Alla konsekvenskedjor i briefen är därför hypoteser och testförslag.
