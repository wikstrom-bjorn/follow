# Data: vad stannar, vad lämnar

Kort princip: **allt projektmaterial, alla analyser och alla beslut stannar hos
kunden.** Det enda som lämnar datorn är det modellen behöver för uppgiften,
skickat till den leverantör kunden väljer – eller ingenting, med en lokal modell.

## Vad som stannar

- `follow/intake.md`, `follow/reviews/`, `follow/ledger.md`
- `follow/underlag/` med kopior, `manifest.jsonl` och SHA-256-hashar
- Alla briefs, PDF:er och beslut
- Inget Follow-konto, ingen Follow-server, ingen telemetri eller analys

Materialet är vanliga filer. Det går att läsa, exportera och radera med
systemets egna verktyg; raderas mappen är det borta lokalt.

## Vad som tillfälligt lämnar

| Läge | Vad lämnar datorn |
| --- | --- |
| Egen lokal modell (Ollama m.fl.) | Inget – fullt lokalt |
| SubQ API | Prompten: intake-underlaget och de textdelar uppgiften behöver |
| Hostad SaaS (framtida) | Underlaget även till Follows server – ett annat löfte, kräver eget avtal |

**Fullt lokalt betyder din egen lokala modell.** Körs granskningen via SubQ API
är den inte fullt lokal, ens om alla filer stannar hos dig.

Endast det varje uppgift behöver skickas. Hela projektmappen skickas aldrig
automatiskt, och underlagsmanifestet skickas inte som sådant.

## Det som måste avtalas, inte antas

Vad modellleverantören gör med data efter anropet – lagringstid, loggning,
träning – är **UNKNOWN** tills det står i kundens avtal. SubQ erbjuder ZDR och
privat deployment via enterprise-vägen; det ska vara dokumenterat per kund.

## Formuleringen vi använder

> Alla projekt, analyser och beslut stannar på din dator. Det enda som lämnar
> är det modellen behöver för uppgiften, skickat till den leverantör du väljer
> – eller ingenting, med din egen lokala modell.

Det är *local-first*, inte *allt lokalt*. Skillnaden ska sägas, inte suddas ut.
