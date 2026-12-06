# Intake – Aula – cloud GPU (issue #98)

Fyll i `svar` och `status` per fråga. Status: DOK, TEAM eller OKÄNT.
Tomt svar räknas alltid som OKÄNT.

## 1. Produkt och syfte

### Vad gör produkten, i en mening?
- svar: Aula är en gratis, öppen källkodsbaserad skrivbordsstudieapp som konverterar anteckningar, presentationer eller gamla prov till kurser med AI-tutor, lektioner, övningar, flashkort och simuleringar av prov.
- status: DOK
- källa: README.md (AI-utkast, ej granskat)

## 1. Produkt och syfte

### Vilken version granskas, och vad är nytt mot föregående?
- svar: Issue #98: förslag om moln-GPU-stöd (t.ex. VRAMfarm) så att användare utan kraftfull dator kan använda AI-funktionerna. Inte implementerat. Avvägning: fler kan använda AI, men kursmaterial och frågor kan då lämna den lokala datorn.
- status: TEAM
- källa: github.com/luumlabs/aula/issues/98 (förslag, ingen kod)

## 1. Produkt och syfte

### Vilken nytta är avsedd, och för vem räknas den?
- svar: Avsedd nytta är att studenter kan skapa sina egna kurser från material (anteckningar, slides) med hjälp av en AI-tutor som ger lektioner, övningar och flashkort. Den räknas för studenter.
- status: DOK
- källa: README.md (AI-utkast, ej granskat)

## 1. Produkt och syfte

### Hur görs arbetet i dag utan produkten? (Om svaret är "det görs inte" – varför behövs det nu?)
- svar: 
- status: OKÄNT

## 2. Användare och berörda

### Vem använder produkten dagligen?
- svar: Studenter.
- status: DOK
- källa: README.md (AI-utkast, ej granskat)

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
- svar: 
- status: OKÄNT

## 3. Data

### Var lagras de, hur länge, och vem kan komma åt dem?
- svar: Lokalt på användarens dator eller egen server; inget konto, ingen analys. Endast det varje uppgift behöver skickas till vald AI-leverantör; med lokal modell lämnar inget datorn. Moln-GPU enligt #98 är ett förslag, inte dagens drift.
- status: DOK
- källa: README.md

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
- svar: Appen körs lokalt på användarens dator (Windows, macOS, Linux) eller på deras egna server. Den kan också använda en lokal LLM som kör offline. Det görs för att vara gratis, utan konto och utan spårning.
- status: DOK
- källa: README.md (AI-utkast, ej granskat)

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
- svar: 
- status: OKÄNT

## 5. Beroenden

### Vilka modeller, API:er och leverantörer krävs?
- svar: 
- status: OKÄNT

## 5. Beroenden

### Vad händer om de försvinner, blir dyrare eller ändrar beteende?
- svar: 
- status: OKÄNT

## 5. Beroenden

### Finns en reservväg, och är den dokumenterad – eller bara antagen?
- svar: 
- status: OKÄNT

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
