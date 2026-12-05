# Intake – frågebatteri före scenariogenerering

Varje svar märks med sin status, samma uppdelning som workshopen använder:

- **DOK** – dokumenterat (finns i en källa: dokument, avtal, kod, mätning)
- **TEAM** – teamets uppgift eller tro, utan dokumentation
- **OKÄNT** – ingen vet eller inget har prövats

Målet är inte kompletta svar. Målet är att okunnigheten blir synlig innan den blir en överraskning.

## 1. Produkt och syfte
- Vad gör produkten, i en mening?
- Vilken version granskas, och vad är nytt mot föregående?
- Vilken nytta är avsedd, och för vem räknas den?
- Hur görs arbetet i dag utan produkten? (Om svaret är "det görs inte" – varför behövs det nu?)

## 2. Användare och berörda
- Vem använder produkten dagligen?
- Vem godkänner eller betalar?
- Vem berörs utan att själv använda den? (anhöriga, kunder, medborgare, anställda)
- Vilka kan inte säga nej till att användas? (barn, klienter, boende, arbetstagare)
- Vem förlorar något om produkten lyckas?

## 3. Data
- Vilka uppgifter behandlas? Vilka är personuppgifter, känsliga eller hemliga?
- Var lagras de, hur länge, och vem kan komma åt dem?
- Tränas modellen på data från användarna? Går det att välja bort?
- Vad händer med data när en kund lämnar?

## 4. Driftsättning
- Lokalt, egen server, AWS eller annan molntjänst? Varför just det?
- Vem driftar, uppdaterar och felsöker?
- Vad händer om leverantören ändrar pris, modell eller villkor?
- Kostnad per användning eller per användare?

## 5. Beroenden
- Vilka modeller, API:er och leverantörer krävs?
- Vad händer om de försvinner, blir dyrare eller ändrar beteende?
- Finns en reservväg, och är den dokumenterad – eller bara antagen?

## 6. Människa i loopen
- Vem godkänner output innan den får konsekvenser?
- Vem kan stoppa systemet, och hur?
- Vad händer när ingen granskar – tystnar systemet eller fortsätter det?
- Vem ansvarar när det blir fel?

## 7. Fel och återställning
- Vad är sista kända goda läge, och hur återställs det?
- Är handlingarna reversibla? Vilka är irreversibla?
- Hur upptäcks ett fel – av systemet, av en användare eller först av en berörd?
- Vad sägs till drabbade, och av vem?

## 8. Ansvar och regler
- Vilken roll är ansvarig beslutsägare?
- Berörs GDPR, AI Act eller sektorsregler? Vem har bedömt det?
- Vilka avtal och villkor gäller för modellen och dess output?

## 9. Skala och långsiktighet
- Vad händer vid tio och hundra gånger fler användare?
- Vad händer om tio år – vem äger och underhåller då?
- Vilka effekter syns först efter breddning?

## 10. Utanför systemet
- Vilka antar att produkten fungerar och slutar kontrollera själva?
- Vilken kunskap måste finnas kvar i organisationen när systemet står still?
- Vad mäts inte i dag, och vem vinner på att det inte mäts?
