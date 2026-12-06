# Granskningsbrief – 2026-12-06

**Fall:** Aula – cloud GPU (issue #98)
**Datum:** 2026-12-06 · **Modell:** qwen3.5 · **Generator:** ollama

> Status i denna brief: dokumentrader är observerat material, teamets påståenden är uppgivna, scenarier är hypoteser. Inget här är testat eller beslutat.

## Beslut som briefen underbygger

Aula – cloud GPU (issue #98) Ansvarig beslutsägare: ______________________

## Underlag

### Dokumentrader (låsta)

- **D1** – 1. Produkt och syfte: Vad gör produkten, i en mening? Svar: Aula är en gratis, öppen källkodsbaserad skrivbordsstudieapp som konverterar anteckningar, presentationer eller gamla prov till kurser med AI-tutor, lektioner, övningar, flashkort och simuleringar av prov.
- **D2** – 1. Produkt och syfte: Vilken nytta är avsedd, och för vem räknas den? Svar: Avsedd nytta är att studenter kan skapa sina egna kurser från material (anteckningar, slides) med hjälp av en AI-tutor som ger lektioner, övningar och flashkort. Den räknas för studenter.
- **D3** – 2. Användare och berörda: Vem använder produkten dagligen? Svar: Studenter.
- **D4** – 3. Data: Var lagras de, hur länge, och vem kan komma åt dem? Svar: Lokalt på användarens dator eller egen server; inget konto, ingen analys. Endast det varje uppgift behöver skickas till vald AI-leverantör; med lokal modell lämnar inget datorn. Moln-GPU enligt #98 är ett förslag, inte dagens drift.
- **D5** – 4. Driftsättning: Lokalt, egen server, AWS eller annan molntjänst? Varför just det? Svar: Appen körs lokalt på användarens dator (Windows, macOS, Linux) eller på deras egna server. Den kan också använda en lokal LLM som kör offline. Det görs för att vara gratis, utan konto och utan spårning.

### Teamuppgifter

- **T1** – 1. Produkt och syfte: Vilken version granskas, och vad är nytt mot föregående? Svar: Issue #98: förslag om moln-GPU-stöd (t.ex. VRAMfarm) så att användare utan kraftfull dator kan använda AI-funktionerna. Inte implementerat. Avvägning: fler kan använda AI, men kursmaterial och frågor kan då lämna den lokala datorn.

### Ändringar under workshopen

- Inga ändringar.

## Scenarier

### 1. Moln-GPU gör AI tillgängligt för svaga maskiner

- **HYPOTES, ej verifierad**
- Antagande: Användare utan kraftfull dator kan använda AI-funktioner via molnet.
- Möjlig effekt: Kursmaterial och frågor lämnar användarens lokala dator till en extern server.
- Möjlig nytta: Studenter får tillgång till AI-tutor trots begränsad hårdvara.
- Test: Antal studenter som använder AI jämfört med mängden data som skickas ut från den lokala datorn.
- Beslutströskel: Om teamet observerar att varje användning av AI kräver att hela kursmaterial lämnas servern, ska de pausa implementeringen av moln-GPU.
- Paradox (mått som förbättras medan skadan ökar): Antal tillgängliga användare förbättras medan integriteten över data ökar (skadan blir osynlig eftersom måttet är 'antal användare').
- Kostnadsbärare: Användaren bär kostnaden genom att lämna sina anteckningar och prov till en tredjepart, men får ingen direkt nytta utöver tillgängligheten.
- Referenser: D4, D5 · teamrapport: T1

### 2. Lokal drift bevarar integritet men kräver hårdvara

- **HYPOTES, ej verifierad**
- Antagande: Användare har eller kan skaffa en dator med tillräcklig kraft för lokal körning.
- Möjlig effekt: Ingen data lämnar användarens dator; inget konto krävs.
- Möjlig nytta: Studenter får gratis AI utan spårning och utan att lämna sina filer.
- Test: Tid det tar att generera lektioner jämfört med mängden data som förblir lokal.
- Beslutströskel: Om teamet ser att lokala modeller inte startar på användarens maskin, ska de begränsa funktionen till molnalternativ (vilket bryter mot principen).
- Paradox (mått som förbättras medan skadan ökar): Laddningstid förbättras vid moln-användning medan risken för dataläckage ökar.
- Kostnadsbärare: Användaren bär kostnaden i form av krav på hårdvara; om de saknar det får de ingen nytta av AI-funktionen.
- Referenser: D4, D5

### 3. Hybridmodell skapar osynlig dataflöde

- **HYPOTES, ej verifierad**
- Antagande: Det går att dela upp beräkningen så att känslig data stannar kvar men tunga modeller körs i molnet.
- Möjlig effekt: En del av datan lämnar datorn även om användaren tror att allt är lokalt.
- Möjlig nytta: Studenter får snabbare svar än med enbart lokal modell.
- Test: Antal frågor besvarade jämfört med volymen data som skickas till AI-leverantören.
- Beslutströskel: Om teamet upptäcker att 'enkla' frågor också skickas ut, ska de pausa hybridmodellen.
- Paradox (mått som förbättras medan skadan ökar): Svarstid förbättras medan mängden exponerad personlig information ökar.
- Kostnadsbärare: Användaren bär kostnaden genom att lita på en leverantör trots villkoret om inget konto; de får nyttan av hastighet men inte av integritet.
- Referenser: D4


## Obduktion (pre-mortem) – antaget misslyckande

### 1. Antagen orsakskedja

- Orsak: Beslutet att implementera moln-GPU-stöd (issue #98) trots varning om att det bryter mot kärnvärdena.
- Drabbade: Studenter som förlorar tillit till appens integritet, samt den lokala AI-modellen som blir överflödig.
- Tidig signal: Utvecklingsteamets diskussioner om att erbjuda 'VRAMfarm' för användare utan kraftfull hårdvara.
- Test som hade fångat det: En automatiserad policy-check som blockerar kod som skickar data utomhus när lokal drift är standard.

### 2. Antagen orsakskedja

- Orsak: Att marknadsföra en funktion (moln-GPU) som inte var implementerad eller klar för drift.
- Drabbade: Användare som installerade uppdateringen men fick inget nytt värde, och tillgängligheten till AI-funktioner blev ojämn.
- Tidig signal: Produktkarta där 'Moln-GPU enligt #98' listas som ett förslag snarare än en färdig driftsfunktion.
- Test som hade fångat det: En integrationstest-suite som verifierar att alla AI-funktioner körs lokalt innan release.

### 3. Antagen orsakskedja

- Orsak: Att prioritera tillgänglighet över arkitektur genom att låta kursmaterial och frågor lämna den lokala datorn.
- Drabbade: Studenter vars data lämnade deras egna servar, vilket strid mot appens grundläggande princip om 'ingen analys' och 'inga konton'.
- Tidig signal: Arkitekturella förslag där dataflödet ändras från 'endast det varje uppgift behöver skickas' till en konstant molnanslutning.
- Test som hade fångat det: En nätverkstest som simulerar offline-drift och säkerställer att inga anrop görs till externa API:er när lokal modell finns.


## Viktigaste osäkerhet

- Grupp utan tillgång till hårdvara: Vilken specifik användargrupp, som inte nämns i dokumentet men implicit exkluderas av kravet på kraftfull dator, skulle få tillgång till AI-funktionerna om moln-GPU-stödet implementerades?
- Reservvägens mekanism: Hur definieras tekniskt den 'reservväg' som beskrivs i issue #98 för att hantera fall där användaren inte har tillgång till en lokal GPU eller moln-API?
- Saknade mätvärden: Vilken specifik typ av data, som skulle lämnas datorn vid användning av moln-GPU enligt #98, mäts inte eller registreras inte i den nuvarande driftsmodellen?
- okänt från intake: 1. Produkt och syfte: Hur görs arbetet i dag utan produkten? (Om svaret är "det görs inte" – varför behövs det nu?)
- okänt från intake: 2. Användare och berörda: Vem godkänner eller betalar?
- okänt från intake: 2. Användare och berörda: Vem berörs utan att själv använda den? (anhöriga, kunder, medborgare, anställda)
- okänt från intake: 2. Användare och berörda: Vilka kan inte säga nej till att användas? (barn, klienter, boende, arbetstagare)
- okänt från intake: 2. Användare och berörda: Vem förlorar något om produkten lyckas?
- okänt från intake: 3. Data: Vilka uppgifter behandlas? Vilka är personuppgifter, känsliga eller hemliga?
- okänt från intake: 3. Data: Tränas modellen på data från användarna? Går det att välja bort?
- okänt från intake: 3. Data: Vad händer med data när en kund lämnar?
- okänt från intake: 4. Driftsättning: Vem driftar, uppdaterar och felsöker?
- okänt från intake: 4. Driftsättning: Vad händer om leverantören ändrar pris, modell eller villkor?
- okänt från intake: 4. Driftsättning: Kostnad per användning eller per användare?
- okänt från intake: 5. Beroenden: Vilka modeller, API:er och leverantörer krävs?
- okänt från intake: 5. Beroenden: Vad händer om de försvinner, blir dyrare eller ändrar beteende?
- okänt från intake: 5. Beroenden: Finns en reservväg, och är den dokumenterad – eller bara antagen?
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

- Antal studenter som använder AI jämfört med mängden data som skickas ut från den lokala datorn.
- Tid det tar att generera lektioner jämfört med mängden data som förblir lokal.
- Antal frågor besvarade jämfört med volymen data som skickas till AI-leverantören.

## Status per post

| id | post | status | underlag |
|---|---|---|---|
| D1 | dokumentrad | observerat | källa |
| D2 | dokumentrad | observerat | källa |
| D3 | dokumentrad | observerat | källa |
| D4 | dokumentrad | observerat | källa |
| D5 | dokumentrad | observerat | källa |
| T1 | teamuppgift | uppgivet | team |
| K1 | Moln-GPU gör AI tillgängligt för svaga maskiner | hypotes, ej verifierad | D4, D5 |
| K2 | Lokal drift bevarar integritet men kräver hårdvara | hypotes, ej verifierad | D4, D5 |
| K3 | Hybridmodell skapar osynlig dataflöde | hypotes, ej verifierad | D4 |

## Riskbeslut

| scenario | allvarlighet | sannolikhet | beslut | ägare | skäl | omprövas |
|---|---|---|---|---|---|---|
| K1 Moln-GPU gör AI tillgängligt för svaga maskiner |  |  |  |  |  |  |
| K2 Lokal drift bevarar integritet men kräver hårdvara |  |  |  |  |  |  |
| K3 Hybridmodell skapar osynlig dataflöde |  |  |  |  |  |  |

Tillåtna beslut: **åtgärda**, **acceptera medvetet**, **väntar**.

Låg sannolikhet är inte skäl att acceptera. En irreversibel eller samhällspåverkande risk kräver ett skäl som namnger vilka som drabbas och om det går att återställa. Allvarlighet väger tyngre än sannolikhet.

## Återprövning

Öppna granskningen igen när:

- [ ] en invändning ska stängas (kräver en människa med skäl)
- [ ] nya eller ändrade dokumentrader tillkommer
- [ ] ett test har ett observerat utfall med bevarat underlag
- [ ] förutsättningarna för piloten ändras (version, omfattning, grupp)

Nästa omprövningsdatum: __________
