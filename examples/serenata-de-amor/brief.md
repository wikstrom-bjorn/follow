# Granskningsbrief – 2026-12-05

**Fall:** Serenata de Amor
**Datum:** 2026-12-05 · **Modell:** qwen3.5 · **Generator:** ollama

> Status i denna brief: dokumentrader är observerat material, teamets påståenden är uppgivna, scenarier är hypoteser. Inget här är testat eller beslutat.

## Beslut som briefen underbygger

Serenata de Amor Ansvarig beslutsägare: ______________________

## Underlag

### Dokumentrader (låsta)

- **D1** – 1. Produkt och syfte: Vad gör produkten, i en mening? Svar: Oppna kallkodsverktyg for att gora offentlig data anvandbar: Rosie analyserar brasilianska kongressledamoters utgifter med AI och Jarbas lat medborgare blad dra misstankarna.
- **D2** – 1. Produkt och syfte: Vilken nytta är avsedd, och för vem räknas den? Svar: Empowering citizens with data - fokus på smarta medborgare, ansvarsutkrävande och öppen kunskap, i stället för smarta städer och övervakning.
- **D3** – 2. Användare och berörda: Vem berörs utan att själv använda den? (anhöriga, kunder, medborgare, anställda) Svar: Kongressledamöter vars utgifter flaggas och diskuteras offentligt.
- **D4** – 3. Data: Vilka uppgifter behandlas? Vilka är personuppgifter, känsliga eller hemliga? Svar: Offentliga utgiftsdata från brasilianska deputeradekammaren, senaten och kommuner, inklusive kongressledamöters utgifter.
- **D5** – 4. Driftsättning: Lokalt, egen server, AWS eller annan molntjänst? Varför just det? Svar: Docker Compose för hela stacken lokalt; Jarbas är också en driftsatt webbplats.
- **D6** – 4. Driftsättning: Vem driftar, uppdaterar och felsöker? Svar: Communityn via GitHub, med en Telegram-grupp på 700+ medlemmar som stöd.
- **D7** – 5. Beroenden: Vilka modeller, API:er och leverantörer krävs? Svar: Python/Django, Elm, Docker Compose och serenata-toolbox; data från brasilianska myndigheter.
- **D8** – 6. Människa i loopen: Vem godkänner output innan den får konsekvenser? Svar: En misstanke är en startpunkt för validering, inte ett beslut - medborgarna granskar dem i Jarbas.

### Teamuppgifter

- **T1** – 2. Användare och berörda: Vilka kan inte säga nej till att användas? (barn, klienter, boende, arbetstagare) Svar: Kongressledamöterna som granskas - de kan inte välja bort analysen.
- **T2** – 2. Användare och berörda: Vem förlorar något om produkten lyckas? Svar: Kongressledamöter som pekas ut, och de som pekas ut felaktigt.
- **T3** – 7. Fel och återställning: Är handlingarna reversibla? Vilka är irreversibla? Svar: En offentligt diskuterad misstanke om en namngiven person är svår att ta tillbaka.
- **T4** – 10. Utanför systemet: Vilka antar att produkten fungerar och slutar kontrollera själva? Svar: Medborgare som litar på Jarbas misstankar utan att själva gå till kallan.

### Ändringar under workshopen


## Scenarier

### 1. AI-hallucinationer skapar falska misstankar

- **HYPOTES, ej verifierad**
- Antagande: Att AI-modellen korrekt kopplar utgifter till specifika kongressledamöter utan att generera falska namn eller belopp.
- Möjlig effekt: Medborgare i Jarbas får felaktiga misstankar mot oskyldiga ledamöter, vilket skadar deras rykte och kan leda till onödiga politiska konfrontationer.
- Möjlig nytta: Ingen direkt nytta; istället minskar litaet på verktyget om falska flaggar upprepas.
- Test: Antal AI-genererade misstankar jämfört med antalet verifierade utgifter i källan, där mätningen är andelen falska positiva flaggar.
- Beslutströskel: Om andelen falska flaggar överstiger en viss tröskel (definierad av teamet) ska AI-analysen pausas tills modellen rekalibreras.
- Referenser: D1, D4

### 2. Lokalt drift gör verktyget tillgängligt för alla

- **HYPOTES, ej verifierad**
- Antagande: Att Docker Compose-stacken kan köras lokalt av varje medborgare utan beroende av externa API:er som faller bort.
- Möjlig effekt: Om internetuppkoppling eller lokala resurser saknas blir verktyget oförbrukbart, vilket hindrar medborgarna från att själva granska data.
- Möjlig nytta: Ökad autonomi för medborgare att kontrollera utgifter utan att lita på centraliserade servrar.
- Test: Andel användare som kan starta lokalt jämfört med andel som kräver extern API-tillgång, där mätningen är drifttid per enhet.
- Beslutströskel: Om drifttiden för lokala installationer sjunker under en viss nivå ska teamet begränsa distributionen tills stabiliteten återställs.
- Referenser: D5, D7

### 3. Telegram-gruppens stöd är kritiskt men sårbart

- **HYPOTES, ej verifierad**
- Antagande: Att Telegram-gruppen på 700+ medlemmar fungerar som en stabil kanal för att validera misstankar och lösa fel.
- Möjlig effekt: Om gruppen blir inaktuell eller upphör med att fungera, saknas den mänskliga loopen för att godkänna output innan konsekvenser inträffar.
- Möjlig nytta: Snabb feedback och kollektiv intelligens för att korrigera AI-fel snabbt.
- Test: Respons-tid i Telegram-gruppen jämfört med tid det tar för en enskild misstanke att bli validerad, där mätningen är total drifttid utan stöd.
- Beslutströskel: Om respons-tiden i gruppen ökar markant eller medlemmar lämnar ska teamet pausa nya flaggar tills communityn återstabiliseras.
- Referenser: D6, D8 · teamrapport: T3


## Viktigaste osäkerhet

- Förbisedd grupp: Vilka konsekvenser drabbas de medborgare som felaktigt pekas ut av AI:n för, och hur hanteras deras rätt till rätta när en misstanke visat sig vara falsk?
- Reservvägens funktion: Hur säkerställs det att medborgare som inte har tillgång till internet eller tekniska förutsättningar ändå kan granska och validera de flaggade utgifterna via Jarbas?
- Vad som inte mäts: Hur mäter man den långsiktiga psykologiska påverkan på kongressledamöterna av att deras privatliv och utgifter permanent exponeras för allmänhetens diskussion, trots att produkten syftar till öppenhet?
- okänt från intake: 1. Produkt och syfte: Vilken version granskas, och vad är nytt mot föregående?
- okänt från intake: 1. Produkt och syfte: Hur görs arbetet i dag utan produkten? (Om svaret är "det görs inte" – varför behövs det nu?)
- okänt från intake: 2. Användare och berörda: Vem använder produkten dagligen?
- okänt från intake: 2. Användare och berörda: Vem godkänner eller betalar?
- okänt från intake: 3. Data: Var lagras de, hur länge, och vem kan komma åt dem?
- okänt från intake: 3. Data: Tränas modellen på data från användarna? Går det att välja bort?
- okänt från intake: 3. Data: Vad händer med data när en kund lämnar?
- okänt från intake: 4. Driftsättning: Vad händer om leverantören ändrar pris, modell eller villkor?
- okänt från intake: 4. Driftsättning: Kostnad per användning eller per användare?
- okänt från intake: 5. Beroenden: Vad händer om de försvinner, blir dyrare eller ändrar beteende?
- okänt från intake: 5. Beroenden: Finns en reservväg, och är den dokumenterad – eller bara antagen?
- okänt från intake: 6. Människa i loopen: Vem kan stoppa systemet, och hur?
- okänt från intake: 6. Människa i loopen: Vad händer när ingen granskar – tystnar systemet eller fortsätter det?
- okänt från intake: 6. Människa i loopen: Vem ansvarar när det blir fel?
- okänt från intake: 7. Fel och återställning: Vad är sista kända goda läge, och hur återställs det?
- okänt från intake: 7. Fel och återställning: Hur upptäcks ett fel – av systemet, av en användare eller först av en berörd?
- okänt från intake: 7. Fel och återställning: Vad sägs till drabbade, och av vem?
- okänt från intake: 8. Ansvar och regler: Vilken roll är ansvarig beslutsägare?
- okänt från intake: 8. Ansvar och regler: Berörs GDPR, AI Act eller sektorsregler? Vem har bedömt det?
- okänt från intake: 8. Ansvar och regler: Vilka avtal och villkor gäller för modellen och dess output?
- okänt från intake: 9. Skala och långsiktighet: Vad händer vid tio och hundra gånger fler användare?
- okänt från intake: 9. Skala och långsiktighet: Vad händer om tio år – vem äger och underhåller då?
- okänt från intake: 9. Skala och långsiktighet: Vilka effekter syns först efter breddning?
- okänt från intake: 10. Utanför systemet: Vilken kunskap måste finnas kvar i organisationen när systemet står still?
- okänt från intake: 10. Utanför systemet: Vad mäts inte i dag, och vem vinner på att det inte mäts?

## Föreslagna tester

- Antal AI-genererade misstankar jämfört med antalet verifierade utgifter i källan, där mätningen är andelen falska positiva flaggar.
- Andel användare som kan starta lokalt jämfört med andel som kräver extern API-tillgång, där mätningen är drifttid per enhet.
- Respons-tid i Telegram-gruppen jämfört med tid det tar för en enskild misstanke att bli validerad, där mätningen är total drifttid utan stöd.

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
| T1 | teamuppgift | uppgivet | team |
| T2 | teamuppgift | uppgivet | team |
| T3 | teamuppgift | uppgivet | team |
| T4 | teamuppgift | uppgivet | team |
| K1 | AI-hallucinationer skapar falska misstankar | hypotes, ej verifierad | D1, D4 |
| K2 | Lokalt drift gör verktyget tillgängligt för alla | hypotes, ej verifierad | D5, D7 |
| K3 | Telegram-gruppens stöd är kritiskt men sårbart | hypotes, ej verifierad | D6, D8 |

## Riskbeslut

| scenario | allvarlighet | sannolikhet | beslut | ägare | skäl | omprövas |
|---|---|---|---|---|---|---|
| K1 AI-hallucinationer skapar falska misstankar |  |  |  |  |  |  |
| K2 Lokalt drift gör verktyget tillgängligt för alla |  |  |  |  |  |  |
| K3 Telegram-gruppens stöd är kritiskt men sårbart |  |  |  |  |  |  |

Tillåtna beslut: **åtgärda**, **acceptera medvetet**, **väntar**.

Låg sannolikhet är inte skäl att acceptera. En irreversibel eller samhällspåverkande risk kräver ett skäl som namnger vilka som drabbas och om det går att återställa. Allvarlighet väger tyngre än sannolikhet.

## Återprövning

Öppna granskningen igen när:

- [ ] en invändning ska stängas (kräver en människa med skäl)
- [ ] nya eller ändrade dokumentrader tillkommer
- [ ] ett test har ett observerat utfall med bevarat underlag
- [ ] förutsättningarna för piloten ändras (version, omfattning, grupp)

Nästa omprövningsdatum: __________
