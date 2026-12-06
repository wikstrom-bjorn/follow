# Granskningsbrief – 2026-12-06

**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-01` · **Granskare:** Codex

**Fall:** Aula: proposed cloud GPU support (issue #98)
**Datum:** 2026-12-06 · **Modell:** handskriven svar-fixture (ingen modellkörning) · **Generator:** handwritten-fixture (not a model)

> Status i denna brief: dokumentrader är observerat material, teamets påståenden är uppgivna, scenarier är hypoteser. Inget här är testat eller beslutat.

## Beslut som briefen underbygger

Aula: proposed cloud GPU support (issue #98) Ansvarig beslutsägare: ______________________

## Underlag

### Dokumentrader (låsta)

- **D1** – 1. Produkt och syfte: Vad gör produkten, i en mening? Svar: Aula är en lokal studieapp som använder elevens kursmaterial för AI-stödda lektioner, övningar och tentamensprov. Källa: https://github.com/luumlabs/aula/blob/e4fba0c/README.md
- **D2** – 1. Produkt och syfte: Vilken version granskas, och vad är nytt mot föregående? Svar: GitHub issue #98 är ett öppet användarförslag om cloud GPU-stöd. Författaren nämner VRAMfarm men säger också att en enklare tjänst kan användas. Det är inte dokumenterat som beslutad roadmap eller implementerad ändring. Källor: https://github.com/luumlabs/aula/issues/98 ; https://github.com/luumlabs/aula/issues/98#issuecomment-7324746127
- **D3** – 1. Produkt och syfte: Vilken nytta är avsedd, och för vem räknas den? Svar: Issueförfattaren föreslår fjärr-GPU för personer utan kraftfull GPU och åtkomst till större modeller vid behov. Källa: https://github.com/luumlabs/aula/issues/98
- **D4** – 2. Användare och berörda: Vem använder produkten dagligen? Svar: README beskriver studenter som målgrupp och studieanvändare; faktiska användningsmönster är inte belagda här. Källa: https://github.com/luumlabs/aula/blob/e4fba0c/README.md
- **D5** – 3. Data: Vilka uppgifter behandlas? Vilka är personuppgifter, känsliga eller hemliga? Svar: Aulas integritetspolicy säger att kurser, framsteg, chattar, dokument, anteckningar och minne lagras lokalt; den AI-uppgift som behövs skickas till användarens valda AI-leverantör. Vad en framtida cloud GPU-integration skulle skicka är okänt. Källa: https://github.com/luumlabs/aula/blob/e4fba0c/docs/PRIVACY.md
- **D6** – 4. Driftsättning: Lokalt, egen server, AWS eller annan molntjänst? Varför just det? Svar: Nuvarande policy beskriver lokal datalagring och valfri AI-leverantör. Issue #98 föreslår VRAMfarm cloud GPU, men implementerings- och driftarkitektur är inte beslutad. Källor: https://github.com/luumlabs/aula/blob/e4fba0c/docs/PRIVACY.md ; https://github.com/luumlabs/aula/issues/98
- **D7** – 4. Driftsättning: Kostnad per användning eller per användare? Svar: Issue #98 föreslår att visa timkostnader och betala för cloud-resurser vid behov; prismodell, kostnadstak och betalningsansvar är inte beslutade. Källa: https://github.com/luumlabs/aula/issues/98
- **D8** – 5. Beroenden: Vilka modeller, API:er och leverantörer krävs? Svar: README beskriver användarvalda AI-leverantörer och lokala modeller. Issue #98 föreslår en remote GPU-tjänst men inte ett bekräftat stöd. Issue #96 föreslår även minskad lokal belastning och sekventiella anrop för mindre GPU:er; inte heller detta är dokumenterat som beslutad ändring. Källor: https://github.com/luumlabs/aula/blob/e4fba0c/README.md ; https://github.com/luumlabs/aula/issues/98 ; https://github.com/luumlabs/aula/issues/96
- **D9** – 5. Beroenden: Finns en reservväg, och är den dokumenterad – eller bara antagen? Svar: README beskriver stöd för lokala modeller och alternativa AI-leverantörer i nuvarande app. Om de skulle finnas kvar som reservvägar vid en cloud GPU-integration är okänt. Källa: https://github.com/luumlabs/aula/blob/e4fba0c/README.md

### Teamuppgifter


### Ändringar under workshopen

- Inga ändringar.

## Scenarier

### 1. Datagränsen flyttar med GPU:n

- **HYPOTES, ej verifierad**
- Antagande: Om användarens valda cloud GPU hanterar en tutoruppgift får den åtminstone det underlag som uppgiften kräver; exakt payload, loggning och retention är okända.
- Möjlig effekt: Kursmaterial eller elevfrågor kan behandlas i fjärrmiljön. Om gräns eller radering är oklar kan eleven inte avgöra vad som lämnade enheten eller få det borttaget.
- Möjlig nytta: Studenter med begränsad lokal hårdvara kan få tillgång till större modeller.
- Test: Jämför lokal och cloud-körning på samma syntetiska kursuppgift. Mät vad som lämnar klienten, vad som skrivs i serverloggar och om material kan raderas; granska även svarskvalitet.
- Beslutströskel: Pausa eller begränsa funktionen om payload, loggar, åtkomst eller radering inte kan visas tydligt för användaren före anslutning.
- Paradox (mått som förbättras medan skadan ökar): Andelen slutförda uppgifter kan stiga samtidigt som mer elevmaterial lämnar den egna enheten utan att eleven förstår var det hamnar.
- Kostnadsbärare: Eleven bär kostnaden för materialexponering och eventuell återställning; nyttan med större modeller tillfaller också eleven.
- Referenser: D5, D6

### 2. En aktiv instans fortsätter kosta

- **HYPOTES, ej verifierad**
- Antagande: Om hyrd instans inte stängs när studierna är klara kan kostnad fortsätta uppstå; issueförslaget nämner hantering och visning av timkostnad men ingen beslutad avstängning eller kostnadsgräns.
- Möjlig effekt: En student eller familj kan mötas av en kostnad som inte motsvarar den upplevda användningen, särskilt om instansen glöms aktiv.
- Möjlig nytta: Studenter kan använda kraftfullare modeller utan att köpa egen GPU.
- Test: Jämför manuell avstängning med föreslagen automatisk avstängning efter inaktivitet. Mät aktiva instanstimmar, fakturerat belopp, avbrutna uppgifter och om användaren såg och bekräftade kostnaden.
- Beslutströskel: Begränsa utrullning om användaren inte kan se pågående kostnad eller stoppa instansen själv.
- Paradox (mått som förbättras medan skadan ökar): Fler lyckade AI-uppgifter kan se ut som bättre tillgänglighet medan kostnaden fortsätter efter att användaren slutat studera.
- Kostnadsbärare: Studenten eller familjen betalar; molnleverantören får intäkt även när den hyrda resursen står oanvänd.
- Referenser: D2, D7

### 3. Molnvägen blir enda vägen som fungerar

- **HYPOTES, ej verifierad**
- Antagande: Om cloud GPU blir märkbart snabbare eller bättre kan användaren börja förlita sig på den trots att nuvarande produkt också beskriver lokala modeller och andra AI-leverantörer.
- Möjlig effekt: Vid nätverksfel, leverantörsavbrott eller kontoproblem kan studier avbrytas; en kvarvarande lokal reserv kan ge annan kvalitet eller saknas för den aktuella kursuppgiften.
- Möjlig nytta: Fler kan använda en kraftfull modell på egen hårdvara.
- Test: Jämför samma studieflöde med cloud GPU tillgänglig och bortkopplad, samt med dokumenterad lokal reserv. Mät om eleven kan fortsätta, vilka funktioner som faller bort och om återupptagning bevarar kursläge.
- Beslutströskel: Pausa bred utrullning om avbrott ger dataförlust eller om den utlovade reservvägen inte klarar ett definierat grundflöde.
- Paradox (mått som förbättras medan skadan ökar): Genomsnittlig svarstid kan förbättras när molnet fungerar samtidigt som fler studiesessioner blir beroende av en extern tjänst.
- Kostnadsbärare: Studenten bär avbrott och omställningsarbete; familj eller skola kan bära följdkostnaden om studietid måste ersättas.
- Referenser: D8, D9


## Obduktion (pre-mortem) – antaget misslyckande

### 1. Antagen orsakskedja

- Orsak: Cloud-integrationen lanseras med otydlig payload och serverretention; elever antar att lokal datalagring betyder att även AI-bearbetningen stannar lokalt.
- Drabbade: Elever vars kursmaterial eller frågor innehåller personliga uppgifter, samt vårdnadshavare eller lärare som inte förstår dataflödet.
- Tidig signal: Frågor från användare om var material behandlas eller varför data syns i leverantörsloggar.
- Test som hade fångat det: Gör en payload- och logggranskning med syntetiskt kursmaterial och verifiera radering före pilot.

### 2. Antagen orsakskedja

- Orsak: En hyrd instans lämnas aktiv efter ett studiepass och skapar en oväntad kostnad.
- Drabbade: Elever och familjer med begränsad betalningsmarginal.
- Tidig signal: Aktiva instanser utan motsvarande aktiv session eller användaren kan inte se ackumulerad kostnad.
- Test som hade fångat det: Prova avstängningsflöde, synlig kostnadsvisning och stoppmöjlighet i kontrollerade testkonton.

### 3. Antagen orsakskedja

- Orsak: Molnmodellen blir enda vägen som klarar en kursuppgift, och avbrott stoppar elever mitt i ett studiepass.
- Drabbade: Elever med instabil uppkoppling eller utan fungerande lokal modell.
- Tidig signal: Uppgifter som inte kan återupptas efter tappad anslutning eller lokal reserv som inte klarar grundflödet.
- Test som hade fångat det: Kör ett avbrottsprov på syntetiskt material och kontrollera återupptagning samt dokumenterad reservväg.


## Viktigaste osäkerhet

- Dataflöde: Vilka delar av kursmaterial och elevfrågor lämnar datorn vid cloud inference, och vilka loggas, hur länge och av vem?
- Kostnadskontroll: Vem skapar och betalar cloud-instansen, och vilka spärrar hindrar kostnad efter att eleven slutat använda den?
- Reservväg: Kan eleven fortsätta ett grundläggande studieflöde när cloud GPU, nätverket eller kontot inte fungerar?
- okänt från intake: 1. Produkt och syfte: Hur görs arbetet i dag utan produkten? (Om svaret är "det görs inte" – varför behövs det nu?)
- okänt från intake: 2. Användare och berörda: Vem godkänner eller betalar?
- okänt från intake: 2. Användare och berörda: Vem berörs utan att själv använda den? (anhöriga, kunder, medborgare, anställda)
- okänt från intake: 2. Användare och berörda: Vilka kan inte säga nej till att användas? (barn, klienter, boende, arbetstagare)
- okänt från intake: 2. Användare och berörda: Vem förlorar något om produkten lyckas?
- okänt från intake: 3. Data: Var lagras de, hur länge, och vem kan komma åt dem?
- okänt från intake: 3. Data: Tränas modellen på data från användarna? Går det att välja bort?
- okänt från intake: 3. Data: Vad händer med data när en kund lämnar?
- okänt från intake: 4. Driftsättning: Vem driftar, uppdaterar och felsöker?
- okänt från intake: 4. Driftsättning: Vad händer om leverantören ändrar pris, modell eller villkor?
- okänt från intake: 5. Beroenden: Vad händer om de försvinner, blir dyrare eller ändrar beteende?
- okänt från intake: 6. Människa i loopen: Vem godkänner output innan den får konsekvenser?
- okänt från intake: 6. Människa i loopen: Vem kan stoppa systemet, och hur?
- okänt från intake: 6. Människa i loopen: Vad händer när ingen granskar – tystnar systemet eller fortsätter det?
- okänt från intake: 6. Människa i loopen: Vem ansvarar när det blir fel?
- okänt från intake: 7. Fel och återställning: Vad är sista kända goda läge, och hur återställs det?
- okänt från intake: 7. Fel och återställning: Är handlingarna reversibla? Vilka är irreversibla?
- okänt från intake: 7. Fel och återställning: Hur upptäcks ett fel – av systemet, av en användare eller först av en berörd?
- okänt från intake: 7. Fel och återställning: Vad sägs till drabbade, och av vem?
- okänt från intake: 8. Ansvar och regler: Vilken roll är ansvarig beslutsägare?
- okänt från intake: 8. Ansvar och regler: Berörs GDPR, AI Act eller sektorsregler? Vem har bedömt det?
- okänt från intake: 8. Ansvar och regler: Vilka avtal och villkor gäller för modellen och dess output?
- okänt från intake: 9. Skala och långsiktighet: Vad händer vid tio och hundra gånger fler användare?
- okänt från intake: 9. Skala och långsiktighet: Vad händer om tio år – vem äger och underhåller då?
- okänt från intake: 9. Skala och långsiktighet: Vilka effekter syns först efter breddning?
- okänt från intake: 10. Utanför systemet: Vilka antar att produkten fungerar och slutar kontrollera själva?
- okänt från intake: 10. Utanför systemet: Vilken kunskap måste finnas kvar i organisationen när systemet står still?
- okänt från intake: 10. Utanför systemet: Vad mäts inte i dag, och vem vinner på att det inte mäts?

## Föreslagna tester

- Jämför lokal och cloud-körning på samma syntetiska kursuppgift. Mät vad som lämnar klienten, vad som skrivs i serverloggar och om material kan raderas; granska även svarskvalitet.
- Jämför manuell avstängning med föreslagen automatisk avstängning efter inaktivitet. Mät aktiva instanstimmar, fakturerat belopp, avbrutna uppgifter och om användaren såg och bekräftade kostnaden.
- Jämför samma studieflöde med cloud GPU tillgänglig och bortkopplad, samt med dokumenterad lokal reserv. Mät om eleven kan fortsätta, vilka funktioner som faller bort och om återupptagning bevarar kursläge.

## Status per post

| id | post | status | underlag |
|---|---|---|---|
| D1 | dokumentrad | observerat | källa |
| D2 | dokumentrad | observerat | källa |
| D3 | dokumentrad | observerat | källa |
| D4 | dokumentrad | observerat | källa |
| D5 | dokumentrad | observerat | källa |
| D6 | dokumentrad | observerat | källa |
| D7 | dokumentrad | observerat | källa |
| D8 | dokumentrad | observerat | källa |
| D9 | dokumentrad | observerat | källa |
| K1 | Datagränsen flyttar med GPU:n | hypotes, ej verifierad | D5, D6 |
| K2 | En aktiv instans fortsätter kosta | hypotes, ej verifierad | D2, D7 |
| K3 | Molnvägen blir enda vägen som fungerar | hypotes, ej verifierad | D8, D9 |

## Riskbeslut

| scenario | allvarlighet | sannolikhet | beslut | ägare | skäl | omprövas |
|---|---|---|---|---|---|---|
| K1 Datagränsen flyttar med GPU:n |  |  |  |  |  |  |
| K2 En aktiv instans fortsätter kosta |  |  |  |  |  |  |
| K3 Molnvägen blir enda vägen som fungerar |  |  |  |  |  |  |

Tillåtna beslut: **åtgärda**, **acceptera medvetet**, **väntar**.

Låg sannolikhet är inte skäl att acceptera. En irreversibel eller samhällspåverkande risk kräver ett skäl som namnger vilka som drabbas och om det går att återställa. Allvarlighet väger tyngre än sannolikhet.

## Återprövning

Öppna granskningen igen när:

- [ ] en invändning ska stängas (kräver en människa med skäl)
- [ ] nya eller ändrade dokumentrader tillkommer
- [ ] ett test har ett observerat utfall med bevarat underlag
- [ ] förutsättningarna för piloten ändras (version, omfattning, grupp)

Nästa omprövningsdatum: __________
