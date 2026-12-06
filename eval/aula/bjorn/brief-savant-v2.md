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

### 1. AI-tutor med ospecificerad datahantering

- **HYPOTES, ej verifierad**
- Antagande: Aula konverterar anteckningar, presentationer eller gamla prov till kurser med AI-tutor, lektioner, övningar, flashkort och provsimuleringar.
- Möjlig effekt: Produkten ger AI-stödda kurser, lektioner, övningar, flashkort och provsimuleringar för studenter. Hur data lagras, hur länge och vem som kan komma åt dem är inte specificerat i den granskade kartan.
- Möjlig nytta: Inte angivet i källan.
- Test: A: användare med rikt material jämfört med B: användare utan känsligt material. Mät vilken data som lämnas, hur länge den finns kvar och vem som kan nå den.
- Beslutströskel: Ingen källa anger ett sådant utfall; därför kan ingen tröskel för att begränsa eller pausa härledas.
- Paradox (mått som förbättras medan skadan ökar): Tillgängligheten till AI-stöd kan förbättras medan dataskadan ökar; skadan blir osynlig om måttet bara är att fler kan skapa kurser.
- Kostnadsbärare: Namnges inte i källan; om materialet innehåller andras uppgifter kan de bära en kostnad utan att få nyttan.
- Bisociation: Avsedd nytta för studenters studier ställs mot bristen på datahanteringsinformation: verktygets syfte är lärande, men scenariot visar att nyttan inte kan bedömas utan att veta vem som får tillgång till materialet.
- Mekanism: Eftersom nyttan räknas för studenter men datafrågan lämnas öppen, uppstår kedjan i glappet mellan användarens studienytta och de data som krävs för att skapa kursen.
- Tid: nära – Studenten ser AI-tutor, lektioner och övningar fungera; datalagring och åtkomst syns inte nödvändigtvis i gränssnittet.; långt – Eventuell ansamling av kursmaterial och beroende av att åtkomstregler faktiskt upprätthålls.
- Berörda: direkt – Studenter som använder appen för att skapa kursmaterial.; indirekt – Personer vars material finns i uppladdade anteckningar eller presentationer.; tredje part – Personer som nämns i materialet men inte använder appen själva.; samhälle – Förtroendet för AI-verktyg i utbildning.
- Indikator: Huruvida datahantering, lagringstid och åtkomst offentliggörs och kan observeras i praktiken.
- Motbevis: Om data lagras lokalt, har tydlig livslängd och ingen obehörig kan komma åt dem, fälls riskdelen av scenariot.
- Konfidens: låg · Reversibel: delvis
- Referenser: D1, D2, D3

### 2. Nödvändig uppgift eller hela kursmaterialet?

- **HYPOTES, ej verifierad**
- Antagande: Aula är gratis, öppen källkod och kan köras lokalt eller på egen server; data lagras lokalt eller på egen server, utan konto och analys, och endast det varje uppgift behöver skickas till vald AI-leverantör.
- Möjlig effekt: Med lokal modell kan inget lämna datorn, men svag hårdvara kan göra lokal körning svår. Om extern beräkning används skickas det varje uppgift behöver till vald leverantör; gränsen för vad som är nödvändigt är avgörande.
- Möjlig nytta: Studenter som vill ha AI-stöd utan konto eller spårning.
- Test: A: lokal modell jämfört med B: extern beräkning för samma uppgift. Mät om uppgiften slutförs, vad som lämnar datorn och om användaren kan se och avböja överföringen.
- Beslutströskel: Om en uppgift inte kan slutföras utan att mer än nödvändigt material lämnar datorn, eller om användaren inte kan se vad som skickas, bör vägen begränsas eller pausas.
- Paradox (mått som förbättras medan skadan ökar): Måttet 'fler kan använda AI' förbättras medan mängden material som lämnar datorn ökar; skadan blir osynlig eftersom appen fortfarande framstår som kontolös och spårningsfri.
- Kostnadsbärare: Studenten bär integritetskostnaden och får samtidigt nyttan; personer i materialet bär kostnaden utan nytta.
- Bisociation: Lokal kontroll ställs mot extern AI-beräkning: användaren vill ha både kraftfull AI och att inget lämnar datorn, men extern beräkning kräver att något skickas.
- Mekanism: Kedjan uppstår därför att AI-tjänsten behöver sammanhang, inte bara en isolerad fråga: ju mer svag hårdvara ska kompenseras, desto lättare glider 'nödvändig uppgift' från en enskild fråga till kursmaterial.
- Tid: nära – AI-svaret fungerar; användaren ser kanske bara en fördröjning eller ett val.; långt – Beroende av den externa vägen och en historik av material hos leverantören; den lokala vägen kan försummas.
- Berörda: direkt – Studenten som använder AI-funktionen.; indirekt – Studiekamrater eller lärare vars text finns i det material som skickas.; tredje part – Personer som nämns i materialet utan att ha valt att det skickas.; samhälle – Tilliten till att lokal-first-utbildningsverktyg verkligen är lokala.
- Indikator: Samma uppgift körs lokalt respektive med extern beräkning; observera vad som skickas, om användaren kan se det och om uppgiften kan slutföras utan extern beräkning.
- Motbevis: Om endast den enskilda uppgiften skickas, användaren tydligt kan avböja och lokal körning klarar samma uppgift, fälls scenariot.
- Konfidens: medel · Reversibel: delvis
- Referenser: D2, D3, D4, D5 · teamrapport: T1

### 3. Reservvägen som kanske saknas

- **HYPOTES, ej verifierad**
- Antagande: Moln-GPU enligt #98 är ett förslag, inte dagens drift. Det antas att användare utan kraftfull dator kan få AI-funktioner via molnet, men det är inte dokumenterat att de har en fungerande lokal reserv.
- Möjlig effekt: Användaren kan få ett val mellan moln och lokalt, men det lokala valet kan saknas just där molnet behövs. Detta hävdar inte att reservvägen finns; den kanske inte gör det.
- Möjlig nytta: Studenter med svag hårdvara får tillgång till AI-funktionerna.
- Test: A: molnassisterad körning på svag dator jämfört med B: lokal/offline körning på samma dator och uppgift. Mät om B slutför uppgiften, vad A skickar och om användaren förstår skillnaden.
- Beslutströskel: Om den lokala vägen inte kan slutföra uppgiften på de datorer molnvägen riktar sig till, ska lokal väg inte presenteras som reserv; begränsa eller pausa tills valet är reellt.
- Paradox (mått som förbättras medan skadan ökar): Måttet 'antal valmöjligheter' förbättras medan den faktiska möjligheten att välja lokalt minskar; skadan blir osynlig eftersom menyn visar flera alternativ.
- Kostnadsbärare: Studenten får nyttan av tillgång men bär också integritetskostnaden; personer i materialet bär kostnaden utan nytta.
- Bisociation: Projektets förklaring att lokal modell är ett alternativ krockar med incitamentslogiken att den som saknar kraftfull dator just är den som har svårast att köra lokalt; de möts på svag hårdvara.
- Mekanism: Om molnet finns för att lösa hårdvarubrist, och lokal körning kräver samma hårdvara, blir reserven svagast där molnet är starkast; valet kan då bli formellt i stället för reellt.
- Tid: nära – Användaren ser flera val och väljer det som fungerar.; långt – Den lokala vägen framstår som möjlig men används inte; material hamnar hos molnet.
- Berörda: direkt – Studenten på en svag dator.; indirekt – Studiekamrater eller lärare vars text finns i materialet.; tredje part – Personer som nämns i materialet utan att ha valt molnvägen.; samhälle – Förtroendet för valfrihet och för att lokal-first är ett reellt löfte.
- Indikator: Om samma uppgift kan slutföras offline på samma svaga dator, och vad som skickas när molnvägen används i stället.
- Motbevis: Om lokal modell klarar samma uppgift offline på de svaga datorerna, eller om molnvägen är ett tydligt komplement utan att lokal väg utlovas, fälls scenariot.
- Konfidens: låg · Reversibel: delvis
- Referenser: D4, D5 · teamrapport: T1


## Obduktion (pre-mortem) – antaget misslyckande

### 1. Antagen orsakskedja

- Orsak: Förtroendet urholkas
- Drabbade: Direkt: studenter utan kraftfull dator (målgruppen som skulle få tillgång), integritetsmedvetna studenter och de som kör offline eller på egen server. Indirekt: underhållare och bidragsgivare som får hantera misstroendet, samt AI-leverantören som blir mellanhand för kursmaterialet.
- Tidig signal: Återkommande frågor i diskussionen kring #98 om vad som skickas, var det lagras och hur man stänger av molnläget; önskemål om lokal modell även när moln-GPU finns. Eftersom Aula saknar konto och analys måste signalen läsas ur ärenden och samtal, inte ur mätvärden.
- Test som hade fångat det: Ett integrationstest med nätverksinspektion som kör en kursgenerering i molnläge och verifierar att endast uppgiftens minimala data lämnar datorn, att inget kursmaterial skickas utöver det, och att lokalt läge inte ger någon utgående trafik. Komplettera med ett UI-test som kräver att gränsen visas innan något skickas.

### 2. Antagen orsakskedja

- Orsak: Lokalt och moln blev olika produkter
- Drabbade: Direkt: studenter på svag hårdvara och studenter som kör offline eller på egen server. Indirekt: underhållare och bidragsgivare som tvingas välja läge, samt studenter som får olika svar beroende på dator.
- Tidig signal: Ärenden av typen ”fungerar lokalt men inte i molnet” (eller tvärtom) och support som svarar olika beroende på läge. Det syns som återkommande oförenliga felrapporter, inte som statistik.
- Test som hade fångat det: Ett matristest som kör samma scenario i lokal modell, på egen server och i moln-GPU och jämför kärnbeteendet: skapa kurs, lektion, övning, flashkort och simulering. Avvikelser ska antingen vara identiska eller explicit dokumenterade; testet fallerar på tysta skillnader.

### 3. Antagen orsakskedja

- Orsak: Beroendet blev en återvändsgränd
- Drabbade: Direkt: studenter utan kraftfull dator, som var hela poängen med #98, och studenter som växlar mellan moln och offline. Indirekt: underhållare, öppen källkodsgemenskapen och AI-leverantören som får ett ensidigt beroende.
- Tidig signal: Kluster av rapporter efter leverantörsändringar, särskilt ”samma fel men bara i molnläge”, och svårigheten att återge fel när Aula saknar konto och analys. Det hade kunnat upptäckas tidigt som ett återkommande mönster i ärenden.
- Test som hade fångat det: Ett kontraktstest mot AI-leverantörens gränssnitt med en stubbe som ändrar beteende eller fallerar, kombinerat med ett återfallstest: kursen ska kunna fortsätta med lokal modell, utan dataförlust, och användaren ska få tydligt besked om vad som hänt.


## Viktigaste osäkerhet

- Förbisedd grupp: offline-användare: Aula kan idag köra en lokal LLM offline, men #98 föreslår moln-GPU (t.ex. VRAMfarm) – vilka behov har studenter utan stabil internetanslutning, och varför täcks de inte i förslaget?
- Reservväg utan moln-GPU: När moln-GPU ännu inte är implementerat, vad händer konkret i nuvarande Aula-version om en student saknar kraftfull dator – faller den tillbaka på lokal LLM, stängs AI-tutorn av, eller något annat?
- Saknade mått för #98: Vilka mått saknas för att bedöma #98 – till exempel latens, kostnad per användare, hur ofta kursmaterial eller frågor lämnar datorn, eller antal genomförda AI-tutor-sessioner?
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

- A: användare med rikt material jämfört med B: användare utan känsligt material. Mät vilken data som lämnas, hur länge den finns kvar och vem som kan nå den.
- A: lokal modell jämfört med B: extern beräkning för samma uppgift. Mät om uppgiften slutförs, vad som lämnar datorn och om användaren kan se och avböja överföringen.
- A: molnassisterad körning på svag dator jämfört med B: lokal/offline körning på samma dator och uppgift. Mät om B slutför uppgiften, vad A skickar och om användaren förstår skillnaden.

## Indikatorer att följa upp

- K1 AI-tutor med ospecificerad datahantering: Huruvida datahantering, lagringstid och åtkomst offentliggörs och kan observeras i praktiken. (motbevis: Om data lagras lokalt, har tydlig livslängd och ingen obehörig kan komma åt dem, fälls riskdelen av scenariot.)
- K2 Nödvändig uppgift eller hela kursmaterialet?: Samma uppgift körs lokalt respektive med extern beräkning; observera vad som skickas, om användaren kan se det och om uppgiften kan slutföras utan extern beräkning. (motbevis: Om endast den enskilda uppgiften skickas, användaren tydligt kan avböja och lokal körning klarar samma uppgift, fälls scenariot.)
- K3 Reservvägen som kanske saknas: Om samma uppgift kan slutföras offline på samma svaga dator, och vad som skickas när molnvägen används i stället. (motbevis: Om lokal modell klarar samma uppgift offline på de svaga datorerna, eller om molnvägen är ett tydligt komplement utan att lokal väg utlovas, fälls scenariot.)

## Status per post

| id | post | status | underlag |
|---|---|---|---|
| D1 | dokumentrad | observerat | källa |
| D2 | dokumentrad | observerat | källa |
| D3 | dokumentrad | observerat | källa |
| D4 | dokumentrad | observerat | källa |
| D5 | dokumentrad | observerat | källa |
| T1 | teamuppgift | uppgivet | team |
| K1 | AI-tutor med ospecificerad datahantering | hypotes, ej verifierad | D1, D2, D3 |
| K2 | Nödvändig uppgift eller hela kursmaterialet? | hypotes, ej verifierad | D2, D3, D4, D5 |
| K3 | Reservvägen som kanske saknas | hypotes, ej verifierad | D4, D5 |

## Riskbeslut

| scenario | allvarlighet | sannolikhet | beslut | ägare | skäl | omprövas |
|---|---|---|---|---|---|---|
| K1 AI-tutor med ospecificerad datahantering |  |  |  |  |  |  |
| K2 Nödvändig uppgift eller hela kursmaterialet? |  |  |  |  |  |  |
| K3 Reservvägen som kanske saknas |  |  |  |  |  |  |

Tillåtna beslut: **åtgärda**, **acceptera medvetet**, **väntar**.

Låg sannolikhet är inte skäl att acceptera. En irreversibel eller samhällspåverkande risk kräver ett skäl som namnger vilka som drabbas och om det går att återställa. Allvarlighet väger tyngre än sannolikhet.

## Återprövning

Öppna granskningen igen när:

- [ ] en invändning ska stängas (kräver en människa med skäl)
- [ ] nya eller ändrade dokumentrader tillkommer
- [ ] ett test har ett observerat utfall med bevarat underlag
- [ ] en indikator är observerad (stödjer eller motbevisar scenariot)
- [ ] förutsättningarna för piloten ändras (version, omfattning, grupp)

Nästa omprövningsdatum: __________
