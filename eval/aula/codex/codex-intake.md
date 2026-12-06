# Intake – Aula: proposed cloud GPU support (issue #98)

Fyll i `svar` och `status` per fråga. Status: DOK, TEAM eller OKÄNT.
Tomt svar räknas alltid som OKÄNT.

## 1. Produkt och syfte

### Vad gör produkten, i en mening?
- svar: Aula är en lokal studieapp som använder elevens kursmaterial för AI-stödda lektioner, övningar och tentamensprov. Källa: https://github.com/luumlabs/aula/blob/e4fba0c/README.md
- status: DOK

## 1. Produkt och syfte

### Vilken version granskas, och vad är nytt mot föregående?
- svar: GitHub issue #98 är ett öppet användarförslag om cloud GPU-stöd. Författaren nämner VRAMfarm men säger också att en enklare tjänst kan användas. Det är inte dokumenterat som beslutad roadmap eller implementerad ändring. Källor: https://github.com/luumlabs/aula/issues/98 ; https://github.com/luumlabs/aula/issues/98#issuecomment-7324746127
- status: DOK

## 1. Produkt och syfte

### Vilken nytta är avsedd, och för vem räknas den?
- svar: Issueförfattaren föreslår fjärr-GPU för personer utan kraftfull GPU och åtkomst till större modeller vid behov. Källa: https://github.com/luumlabs/aula/issues/98
- status: DOK

## 1. Produkt och syfte

### Hur görs arbetet i dag utan produkten? (Om svaret är "det görs inte" – varför behövs det nu?)
- svar: 
- status: OKÄNT

## 2. Användare och berörda

### Vem använder produkten dagligen?
- svar: README beskriver studenter som målgrupp och studieanvändare; faktiska användningsmönster är inte belagda här. Källa: https://github.com/luumlabs/aula/blob/e4fba0c/README.md
- status: DOK

## 2. Användare och berörda

### Vem godkänner eller betalar?
- svar: 
- status: OKÄNT

## 2. Användare och berörda

### Vem berörs utan att själv använda den? (anhöriga, kunder, medborgare, anställda)
- svar: 
- status: OKÄNT

## 2. Användare och berörda

### Vilka kan inte säga nej till att användas? (barn, klienter, boende, arbetstagare)
- svar: 
- status: OKÄNT

## 2. Användare och berörda

### Vem förlorar något om produkten lyckas?
- svar: 
- status: OKÄNT

## 3. Data

### Vilka uppgifter behandlas? Vilka är personuppgifter, känsliga eller hemliga?
- svar: Aulas integritetspolicy säger att kurser, framsteg, chattar, dokument, anteckningar och minne lagras lokalt; den AI-uppgift som behövs skickas till användarens valda AI-leverantör. Vad en framtida cloud GPU-integration skulle skicka är okänt. Källa: https://github.com/luumlabs/aula/blob/e4fba0c/docs/PRIVACY.md
- status: DOK

## 3. Data

### Var lagras de, hur länge, och vem kan komma åt dem?
- svar: 
- status: OKÄNT

## 3. Data

### Tränas modellen på data från användarna? Går det att välja bort?
- svar: 
- status: OKÄNT

## 3. Data

### Vad händer med data när en kund lämnar?
- svar: 
- status: OKÄNT

## 4. Driftsättning

### Lokalt, egen server, AWS eller annan molntjänst? Varför just det?
- svar: Nuvarande policy beskriver lokal datalagring och valfri AI-leverantör. Issue #98 föreslår VRAMfarm cloud GPU, men implementerings- och driftarkitektur är inte beslutad. Källor: https://github.com/luumlabs/aula/blob/e4fba0c/docs/PRIVACY.md ; https://github.com/luumlabs/aula/issues/98
- status: DOK

## 4. Driftsättning

### Vem driftar, uppdaterar och felsöker?
- svar: 
- status: OKÄNT

## 4. Driftsättning

### Vad händer om leverantören ändrar pris, modell eller villkor?
- svar: 
- status: OKÄNT

## 4. Driftsättning

### Kostnad per användning eller per användare?
- svar: Issue #98 föreslår att visa timkostnader och betala för cloud-resurser vid behov; prismodell, kostnadstak och betalningsansvar är inte beslutade. Källa: https://github.com/luumlabs/aula/issues/98
- status: DOK

## 5. Beroenden

### Vilka modeller, API:er och leverantörer krävs?
- svar: README beskriver användarvalda AI-leverantörer och lokala modeller. Issue #98 föreslår en remote GPU-tjänst men inte ett bekräftat stöd. Issue #96 föreslår även minskad lokal belastning och sekventiella anrop för mindre GPU:er; inte heller detta är dokumenterat som beslutad ändring. Källor: https://github.com/luumlabs/aula/blob/e4fba0c/README.md ; https://github.com/luumlabs/aula/issues/98 ; https://github.com/luumlabs/aula/issues/96
- status: DOK

## 5. Beroenden

### Vad händer om de försvinner, blir dyrare eller ändrar beteende?
- svar: 
- status: OKÄNT

## 5. Beroenden

### Finns en reservväg, och är den dokumenterad – eller bara antagen?
- svar: README beskriver stöd för lokala modeller och alternativa AI-leverantörer i nuvarande app. Om de skulle finnas kvar som reservvägar vid en cloud GPU-integration är okänt. Källa: https://github.com/luumlabs/aula/blob/e4fba0c/README.md
- status: DOK

## 6. Människa i loopen

### Vem godkänner output innan den får konsekvenser?
- svar: 
- status: OKÄNT

## 6. Människa i loopen

### Vem kan stoppa systemet, och hur?
- svar: 
- status: OKÄNT

## 6. Människa i loopen

### Vad händer när ingen granskar – tystnar systemet eller fortsätter det?
- svar: 
- status: OKÄNT

## 6. Människa i loopen

### Vem ansvarar när det blir fel?
- svar: 
- status: OKÄNT

## 7. Fel och återställning

### Vad är sista kända goda läge, och hur återställs det?
- svar: 
- status: OKÄNT

## 7. Fel och återställning

### Är handlingarna reversibla? Vilka är irreversibla?
- svar: 
- status: OKÄNT

## 7. Fel och återställning

### Hur upptäcks ett fel – av systemet, av en användare eller först av en berörd?
- svar: 
- status: OKÄNT

## 7. Fel och återställning

### Vad sägs till drabbade, och av vem?
- svar: 
- status: OKÄNT

## 8. Ansvar och regler

### Vilken roll är ansvarig beslutsägare?
- svar: 
- status: OKÄNT

## 8. Ansvar och regler

### Berörs GDPR, AI Act eller sektorsregler? Vem har bedömt det?
- svar: 
- status: OKÄNT

## 8. Ansvar och regler

### Vilka avtal och villkor gäller för modellen och dess output?
- svar: 
- status: OKÄNT

## 9. Skala och långsiktighet

### Vad händer vid tio och hundra gånger fler användare?
- svar: 
- status: OKÄNT

## 9. Skala och långsiktighet

### Vad händer om tio år – vem äger och underhåller då?
- svar: 
- status: OKÄNT

## 9. Skala och långsiktighet

### Vilka effekter syns först efter breddning?
- svar: 
- status: OKÄNT

## 10. Utanför systemet

### Vilka antar att produkten fungerar och slutar kontrollera själva?
- svar: 
- status: OKÄNT

## 10. Utanför systemet

### Vilken kunskap måste finnas kvar i organisationen när systemet står still?
- svar: 
- status: OKÄNT

## 10. Utanför systemet

### Vad mäts inte i dag, och vem vinner på att det inte mäts?
- svar: 
- status: OKÄNT
