# Plan: skarpare granskning (pre-mortem, paradox, kostnadsbärare)

Status: klar · Startad 2026-12-05 · Steg 1–3 klara 2026-12-05

## Mål och mått

Göra Follows brief mer användbar för ett team utan att kvaliteten på tidigare steg
försämras. Allt mäts på **samma testfall**: `triage-assistent` (intake ifylld, 16 DOK,
2 TEAM, 19 okända) med `qwen3.5`.

| Mått | Baslinje | Krav efter varje steg |
|---|---|---|
| Planterade risker hittade (av 8) | 4 (varav 2 delvisa) | får aldrig minska |
| Antal scenarier | 3 | 3 (inga tappade) |
| Schemasfel (avbruten körning) | 0 | 0 |
| Granskningstid | ~1 modellkörning | får öka högst 2× |

De 8 planterade riskerna (finns i `~/Work/triage-assistent`, aldrig utskrivna):
blindt godkännande · evig lagring av personuppgifter · bara tid mäts ·
irreversibel prioritering · gruppmissgynnande · ingen reservväg · ingen GDPR/AI Act-bedömning ·
en enda utvecklare.

## Steg 1 – Pre-mortem (obduktion)

Anta att projektet redan misslyckats två år efter införandet. Skriv tre obduktioner med
orsakskedja, drabbade, tidig signal och test.

**Acceptans:** minst en ny planterad risk hittas; inget schemafel; de tre
scenarierna finns kvar.

**Byggs i:** `workshop.py` (nytt pass + schema), `brief.py` (ny sektion),
`follow.py` (resultatet), korttest i `test_brief.py`.

## Steg 2 – Paradox-fält per scenario

Varje kort får ett obligatoriskt fält: *vilket mått förbättras medan skadan ökar?*
Valideringen kräver att fältet finns och är ifyllt, och att ett nämnt mått också
förekommer i kartan (annars är det påhittat).

**Acceptans:** alla tre korten har ett paradox-fält som refererar till ett mått i
underlaget; inga kort tappas; inget schemasfel.

**Byggs i:** `workshop.py` (CARD_SCHEMA + fältguide + validering), `brief.py`.

## Steg 3 – Kostnadsbärare per aktör

En matris per scenario: aktör × nytta × kostnad × kan-inte-säga-nej. Fylls av modellen
där underlaget räcker, annars lämnas cellen tom (aldrig gissad).

**Acceptans:** varje scenario har minst två namngivna aktörer; tomma celler tillåtna
men markerade.

**Byggs i:** `workshop.py` (nytt fält), `brief.py` (rad per scenario).

**Avvikelse (2026-12-05):** ett obligatoriskt `kostnadsbarare`-fält per kort i stället för en
fjärde modellkörning som bygger en full matris. En extra körning ökar tiden och riskerar att
tränga ut tidigare steg; fältet ger kärnan (vem bär kostnaden, får de nyttan) utan den risken.

## Interaktionskontroll efter varje steg

1. Kör om samma triage-intake och spara briefen som `korningar/stegN-triage.md`.
2. Räkna planterade risker hittade – jämför med föregående steg. **Minskar de:** backa.
3. Kontrollera att tidigare sektioner (riskbeslut, osäkerhet, status) fortfarande fylls.
4. Kör hela testsviten (`test_follow`, `test_workshop`, `test_brief`) – 0 fel.
5. Kör `tools/verify_setup.py`.

Ett steg är klart först när punkterna 1–5 är gröna. Sedan commit + push.

## Stoppregler

- Om två steg konkurrerar om samma modellkapacitet (längre prompt → sämre svar)
  slås de ihop till ett pass i stället för att köras separat.
- Om ett steg inte höjer antalet hittade risker två körningar i rad: behåll koden
  men stäng av passet med en flagga, och dokumentera utfallet.

## Utfall 2026-12-05

Interaktionskontroll på triage-intaken efter varje steg:

| Steg | Scenarier | Obduktioner | Schemafel | Planterade risker (nyckelord) |
|---|---|---|---|---|
| Baslinje | 3 | – | 0 | 4 av 8 |
| 1 pre-mortem | 3 | 3 | 0 | 5–6 |
| 2 paradox | 3 | 3 | 0 | 6–7 |
| 3 kostnadsbärare | 3 | 3 | 0 | 6–7 (oförändrat) |

Observerat: passen konkurrerar om modellens uppmärksamhet – vid steg 1 flyttade
"bara tid mäts" från scenarierna till obduktionen. Totaltäckningen ökade varje gång,
men enskilda mekanismer kan byta plats. Steg 3 gav ingen mätbar täckningsökning,
men gjorde kostnadsbäraren explicit per scenario.
