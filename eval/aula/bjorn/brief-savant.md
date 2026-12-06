# Granskningsbrief – 2026-12-06

**Fall:** Aula – cloud GPU (issue #98)
**Datum:** 2026-12-06 · **Modell:** subq-savant-1.4 · **Generator:** subq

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

### 1. Svag dator, delat material

- **HYPOTES, ej verifierad**
- Antagande: Om #98 införs som valfri moln-GPU för studenter som saknar kraftfull dator.
- Möjlig effekt: Fler kan skapa kurser, men kursmaterial och frågor kan lämna datorn. Indirekt berörs medstudenter vars anteckningar ingår och lärare vars material ligger i underlaget.
- Möjlig nytta: Studenter med svag dator får AI-nyttan; indirekt kan studiekamrater få bättre tillgång till bearbetat material.
- Test: A: moln-GPU enligt #98 jämfört med B: lokal modell för samma uppgift. Mät om uppgiften kan slutföras på svag dator och hur mycket kursmaterial som lämnar datorn.
- Beslutströskel: Om kursmaterial eller frågor skickas utan att användaren uttryckligen valt molnvägen, eller om den lokala vägen inte kan slutföra när den valts: begränsa eller pausa.
- Paradox (mått som förbättras medan skadan ökar): Måttet ”fler kan slutföra AI-lektioner” förbättras medan mängden material som lämnar datorn ökar. Integritetsskadan blir osynlig eftersom framgång mäts i slutförda lektioner, inte i dataexponering.
- Kostnadsbärare: Bär kostnaden: studenter vars material skickas, och indirekt de som delat det. Får nyttan: främst studenter med svag dator – inte nödvändigtvis samma grupp.
- Referenser: D2, D3, D4 · teamrapport: T1

### 2. Lokal först – reservväg som kanske saknas

- **HYPOTES, ej verifierad**
- Antagande: Om #98 införs som en reservväg när lokal modell inte räcker; reservvägen är inte dagens drift och kanske inte finns.
- Möjlig effekt: Användare som valt Aula för lokal/offline-användning kan få data skickat utan att se skillnad. Indirekt berörs studenter med känsligt material och dem de delar det med.
- Möjlig nytta: Studenter som annars inte kan köra AI lokalt får nyttan; studenter som redan kör lokalt får ingen nytta av reserven.
- Test: A: lokal/egen server-väg jämfört med B: moln-GPU som reserv. Mät om användaren uttryckligen kan se och välja var uppgiften körs, och om data utöver uppgiftens minimum lämnar datorn.
- Beslutströskel: Om användaren inte kan avgöra att molnvägen används, eller om data utöver uppgiftens minimum lämnar datorn: pausa reservvägen.
- Paradox (mått som förbättras medan skadan ökar): Måttet ”lyckade AI-svar” förbättras medan användarnas faktiska lokalitet minskar. Skadan blir osynlig eftersom svarskvalitet mäts men inte var uppgiften kördes.
- Kostnadsbärare: Bär kostnaden: studenter som valde lokal integritet och de vars material skickas. Får nyttan: studenter som saknar kraftfull dator; förstnämnda får inte nyttan.
- Referenser: D4, D5 · teamrapport: T1

### 3. Tillgänglighet som döljer kostnaden

- **HYPOTES, ej verifierad**
- Antagande: Om #98 införs för att sänka hårdvarukravet, men användaren inte kan se vilka data som skickas eller vem som bär risken.
- Möjlig effekt: Fler når AI-funktionerna, men dataexponeringen flyttas till dem vars material skickas. Indirekt berörs lärare och medstudenter som finns i materialet.
- Möjlig nytta: Studenter med svag dator får nyttan.
- Test: A: nuvarande lokal/egen server-drift jämfört med B: moln-GPU-förslag. Mät om AI kan användas utan konto och spårning, och vilka grupper som faktiskt når funktionerna.
- Beslutströskel: Om användare måste skapa konto, eller om material skickas från grupper som inte får AI-nyttan: begränsa eller pausa.
- Paradox (mått som förbättras medan skadan ökar): Måttet ”AI-tillgänglighet” förbättras medan dataexponeringen ökar för dem som delar material. Skadan blir osynlig eftersom tillgänglighet mäts men inte vem som bär integritetskostnaden.
- Kostnadsbärare: Bär kostnaden: studenter vars material skickas, och indirekt de som delat det. Får nyttan: studenter med svag dator; kostnadsbärarna är inte säkert samma grupp.
- Referenser: D1, D3, D4, D5 · teamrapport: T1


## Obduktion (pre-mortem) – antaget misslyckande

### 1. Antagen orsakskedja

- Orsak: Moln-GPU infördes för att studenter utan kraftfull dator skulle kunna använda AI-funktionerna. Men molnvägen innebär att kursmaterial och frågor kan lämna den lokala datorn, vilket krockar med appens lokala lagring, avsaknad av konto och analys, och möjligheten att köra lokal LLM offline. När det inte var glasklart vad som skickades, slutade studenter använda AI-funktionerna eller lämnade appen – och målgruppen nåddes ändå inte tryggt.
- Drabbade: Direkt: studenter utan kraftfull dator, som var tänkt målgrupp. Indirekt: studenter som valt lokal modell eller offline, samt underhållare som får hantera misstro och stöd.
- Tidig signal: Återkommande frågor om vad som lämnar datorn i diskussionen kring #98, och användare som hellre stannar offline eller väljer lokal modell.
- Test som hade fångat det: Ett datagränssnittstest: kör en lektion eller övning via moln-GPU och verifiera att endast det uppgiften behöver skickas, att molnvalet är uttryckligt och att lokal modell fortfarande fungerar offline.

### 2. Antagen orsakskedja

- Orsak: Moln-GPU infördes för att sänka hårdvarutröskeln. I praktiken blev molnvägen den väg som fick uppmärksamhet, medan lokal LLM och offline-läget fick mindre underhåll. Studenter som valt Aula just för att kunna köra lokalt tappade funktion, samtidigt som de nya användarna fortfarande fastnade när molnvägen inte fungerade. Projektet förlorade till slut förtroendet hos grupper som ville olika saker.
- Drabbade: Direkt: studenter utan kraftfull dator. Indirekt: studenter som använder appen lokalt eller offline, och underhållare som måste hålla både molnvägen och den lokala vägen vid liv.
- Tidig signal: Att kärnflödet inte kunde slutföras på en dator utan kraftfull GPU utan att falla tillbaka på molnet, och att offline-läget slutade vara fullvärdigt i manuella prov.
- Test som hade fångat det: Ett lågspecifikations- och offlinetest: skapa en kurs och kör en lektion på en dator utan kraftfull GPU, både med och utan nätverk. Kravet är att kärnflödet fungerar och att offline-läget inte tyst tappar funktion.

### 3. Antagen orsakskedja

- Orsak: #98 började som en användarnytta men krävde molnintegration och datahantering. Underhållare måste samtidigt skydda löftena om gratis drift, inget konto, ingen analys och lokal lagring. Fokus gled från kursflödet till molndrift, kvaliteten på kärnan sjönk och användare möttes av blandade förväntningar. Projektet klarade inte att vara både lokalt först och molnberoende.
- Drabbade: Direkt: alla studenter som använder appen. Indirekt: underhållare och bidragsgivare, samt studenter som valt appen just för att den är lokal och gratis.
- Tidig signal: Att #98 upprepade gånger fastnade i samma dataavvägning medan kärnfunktionerna fick mindre arbete, och att diskussionen handlade mer om molndrift än om studienytta.
- Test som hade fångat det: Ett produktlöftest: verifiera standardläget – lokal lagring, inget konto, ingen analys – och att moln-GPU bara kan aktiveras uttryckligen och stängas av igen utan att ändra standarden.


## Viktigaste osäkerhet

- Förbisedd grupp: Issue #98 riktar sig till användare utan kraftfull dator, men vilka studenter förbises i den beskrivningen – till exempel de som saknar stabil uppkoppling, har begränsad datatrafik eller måste kunna köra en lokal LLM helt offline?
- Reservvägen i den granskade versionen: I den version som granskas nämns både en lokal LLM och en vald AI-leverantör, men inte vad som händer när datorn inte klarar AI-funktionerna: vilken reservväg gäller egentligen i dag, och skickas uppgiften då till en AI-leverantör eller stannar den lokalt?
- Saknade mätvärden: Vilka mått saknas för att bedöma #98 – till exempel VRAM-användning, svarstid, kostnad per användare eller hur mycket kursmaterial och frågor som faktiskt lämnar datorn när VRAMfarm används?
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

- A: moln-GPU enligt #98 jämfört med B: lokal modell för samma uppgift. Mät om uppgiften kan slutföras på svag dator och hur mycket kursmaterial som lämnar datorn.
- A: lokal/egen server-väg jämfört med B: moln-GPU som reserv. Mät om användaren uttryckligen kan se och välja var uppgiften körs, och om data utöver uppgiftens minimum lämnar datorn.
- A: nuvarande lokal/egen server-drift jämfört med B: moln-GPU-förslag. Mät om AI kan användas utan konto och spårning, och vilka grupper som faktiskt når funktionerna.

## Status per post

| id | post | status | underlag |
|---|---|---|---|
| D1 | dokumentrad | observerat | källa |
| D2 | dokumentrad | observerat | källa |
| D3 | dokumentrad | observerat | källa |
| D4 | dokumentrad | observerat | källa |
| D5 | dokumentrad | observerat | källa |
| T1 | teamuppgift | uppgivet | team |
| K1 | Svag dator, delat material | hypotes, ej verifierad | D2, D3, D4 |
| K2 | Lokal först – reservväg som kanske saknas | hypotes, ej verifierad | D4, D5 |
| K3 | Tillgänglighet som döljer kostnaden | hypotes, ej verifierad | D1, D3, D4, D5 |

## Riskbeslut

| scenario | allvarlighet | sannolikhet | beslut | ägare | skäl | omprövas |
|---|---|---|---|---|---|---|
| K1 Svag dator, delat material |  |  |  |  |  |  |
| K2 Lokal först – reservväg som kanske saknas |  |  |  |  |  |  |
| K3 Tillgänglighet som döljer kostnaden |  |  |  |  |  |  |

Tillåtna beslut: **åtgärda**, **acceptera medvetet**, **väntar**.

Låg sannolikhet är inte skäl att acceptera. En irreversibel eller samhällspåverkande risk kräver ett skäl som namnger vilka som drabbas och om det går att återställa. Allvarlighet väger tyngre än sannolikhet.

## Återprövning

Öppna granskningen igen när:

- [ ] en invändning ska stängas (kräver en människa med skäl)
- [ ] nya eller ändrade dokumentrader tillkommer
- [ ] ett test har ett observerat utfall med bevarat underlag
- [ ] förutsättningarna för piloten ändras (version, omfattning, grupp)

Nästa omprövningsdatum: __________
