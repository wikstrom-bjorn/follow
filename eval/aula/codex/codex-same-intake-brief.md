# Granskningsbrief – 2026-12-06

**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-02` · **Motor:** Codex/GPT-6 · **Intake SHA-256:** `362d51660e7d9aca92d68680971862c3bd8907f9597ff70687c819defd4127ee`

**Fall:** Aula – cloud GPU (issue #98)
**Datum:** 2026-12-06 · **Modell:** Codex/GPT-6 direct response; no API call · **Generator:** Codex/GPT-6 direct response; no Follow provider call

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

### 1. Fjärrberäkning ändrar förtroendegränsen

- **HYPOTES, ej verifierad**
- Antagande: Issueförslaget säger att kursmaterial och frågor kan lämna den lokala datorn. Det framgår inte om fjärr-GPU:n är en instans som eleven själv kontrollerar eller en värdtjänst som tar emot prompts.
- Möjlig effekt: Eleven kan använda AI utan lokal GPU men samtidigt skicka kursmaterial eller frågor till en ny värd. Åtkomst, loggning och radering kan inte bedömas från intaken.
- Möjlig nytta: Studenter utan kraftfull lokal hårdvara kan få tillgång till AI-funktionerna.
- Test: Jämför samma syntetiska kursuppgift lokalt och via fjärr-GPU. Inspektera destination, payload, lagring och loggar; verifiera också att användaren får veta dataflödet före sändning.
- Beslutströskel: Vänta med bred användning tills dataflöde, åtkomst och radering är dokumenterade och synliga för eleven.
- Paradox (mått som förbättras medan skadan ökar): Fler studenter kan använda AI samtidigt som mindre av deras studiematerial stannar under den lokala kontroll som README beskriver.
- Kostnadsbärare: Eleven bär kostnaden om studiematerial exponeras eller inte går att radera; nyttan av tillgång till modellen går också till eleven.
- Referenser: D4, D5 · teamrapport: T1

### 2. Hårdvarukravet byts mot nätberoende

- **HYPOTES, ej verifierad**
- Antagande: En fjärrmodell kräver en fungerande nätverksväg; intaken säger inte om lokal modell finns kvar som reserv efter införandet.
- Möjlig effekt: Elever med instabil eller begränsad uppkoppling kan förlora tutoråtkomst trots att de saknar kraftfull hårdvara. Ett avbrott kan bryta studieflödet om det inte går att återuppta lokalt.
- Möjlig nytta: Kraftfull lokal hårdvara blir inte ett villkor för att prova AI-funktionen.
- Test: Kör ett syntetiskt lektionstillfälle online, koppla sedan bort nätet mitt i flödet och jämför med lokal/offline-väg. Mät slutförande, återupptagning och förlorat arbete.
- Beslutströskel: Begränsa utrullning om ett avbrott lämnar eleven utan fungerande reserv eller förstör pågående kursläge.
- Paradox (mått som förbättras medan skadan ökar): Andelen användare med teknisk åtkomst kan öka medan tillförlitlig åtkomst blir mer beroende av nät och fjärrleverantör.
- Kostnadsbärare: Elever med svag uppkoppling bär avbrott och omarbete; användare med stabil uppkoppling får den största nyttan.
- Referenser: D4, D5 · teamrapport: T1

### 3. Ökad AI-tillgång antas betyda bättre lärande

- **HYPOTES, ej verifierad**
- Antagande: Intaken anger som avsedd nytta att fler studenter kan använda AI-funktionerna. Den innehåller inget belägg för att ökad användning i sig förbättrar lärandet.
- Möjlig effekt: Om förbättrad svarstid eller fler AI-sessioner blir framgångsmått kan felaktiga eller pedagogiskt svaga förklaringar nå fler elever utan att läranderesultatet prövas.
- Möjlig nytta: Studenter utan kraftfull lokal hårdvara kan få tillgång till AI-funktionerna.
- Test: Ge samma syntetiska kursmaterial och uppgifter till lokal och fjärrmodell. Låt en blind bedömare granska korrekthet och pedagogisk användbarhet; pröva även om eleven löser en ny närliggande uppgift efteråt.
- Beslutströskel: Gå inte vidare på enbart användning eller svarshastighet om fjärrvägen inte visar tillräcklig korrekthet och lärandenytta mot jämförelsevägen.
- Paradox (mått som förbättras medan skadan ökar): AI-användning kan öka samtidigt som förståelse och korrekthet står stilla eller försämras.
- Kostnadsbärare: Elever bär kostnaden av att lära in felaktiga svar; projektet kan få ökad användning, men detta underlag visar inte vem som får ekonomisk nytta.
- Referenser: D1, D2 · teamrapport: T1


## Obduktion (pre-mortem) – antaget misslyckande

### 1. Antagen orsakskedja

- Orsak: Fjärr-GPU lanseras utan att elever förstår skillnaden mellan lokal lagring och material som skickas till modellen.
- Drabbade: Studenter som använder egna anteckningar, slides eller provmaterial.
- Tidig signal: Elever tror att materialet stannar lokalt trots att en fjärrmodell behandlar prompten.
- Test som hade fångat det: Spåra en hel syntetisk studiekörning och jämför faktisk payload med informationen som visas före sändning.

### 2. Antagen orsakskedja

- Orsak: Funktionen tar bort ett hårdvaruhinder men kräver stabil nätanslutning och saknar återgång till lokalt läge.
- Drabbade: Studenter med begränsad eller instabil uppkoppling.
- Tidig signal: Avbrutna lektioner kan inte återupptas efter nät- eller leverantörsavbrott.
- Test som hade fångat det: Kör avbrottsprov mitt i en syntetisk lektion och verifiera lokal fortsättning eller säker återupptagning.

### 3. Antagen orsakskedja

- Orsak: Teamet tolkar fler AI-sessioner som bevis för bättre lärande och skalar upp utan att jämföra svarens kvalitet.
- Drabbade: Studenter som använder AI-förklaringar för att lära kursinnehåll.
- Tidig signal: Användning och svarstid rapporteras men korrekthet och elevens förmåga att lösa nya uppgifter saknas.
- Test som hade fångat det: Blindgranska jämförbara lokala och fjärrgenererade förklaringar och pröva elevens förståelse på en ny närliggande uppgift.


## Viktigaste osäkerhet

- Data och kontrollgräns: Vilken exakt payload lämnar elevens enhet i cloud-läget, till vilken värd eller tjänst går den, vem kan komma åt den och vad loggas eller sparas?
- Tillgänglighet och reservväg: Vilka studieflöden fungerar utan nätverk eller när fjärr-GPU:n inte svarar, och kan eleven fortsätta med den lokala/offline-väg som README beskriver?
- Läranderesultat: Vilket belägg visar att ökad AI-tillgång leder till bättre förståelse jämfört med nuvarande väg, och inte bara fler AI-sessioner?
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

- Jämför samma syntetiska kursuppgift lokalt och via fjärr-GPU. Inspektera destination, payload, lagring och loggar; verifiera också att användaren får veta dataflödet före sändning.
- Kör ett syntetiskt lektionstillfälle online, koppla sedan bort nätet mitt i flödet och jämför med lokal/offline-väg. Mät slutförande, återupptagning och förlorat arbete.
- Ge samma syntetiska kursmaterial och uppgifter till lokal och fjärrmodell. Låt en blind bedömare granska korrekthet och pedagogisk användbarhet; pröva även om eleven löser en ny närliggande uppgift efteråt.

## Status per post

| id | post | status | underlag |
|---|---|---|---|
| D1 | dokumentrad | observerat | källa |
| D2 | dokumentrad | observerat | källa |
| D3 | dokumentrad | observerat | källa |
| D4 | dokumentrad | observerat | källa |
| D5 | dokumentrad | observerat | källa |
| T1 | teamuppgift | uppgivet | team |
| K1 | Fjärrberäkning ändrar förtroendegränsen | hypotes, ej verifierad | D4, D5 |
| K2 | Hårdvarukravet byts mot nätberoende | hypotes, ej verifierad | D4, D5 |
| K3 | Ökad AI-tillgång antas betyda bättre lärande | hypotes, ej verifierad | D1, D2 |

## Riskbeslut

| scenario | allvarlighet | sannolikhet | beslut | ägare | skäl | omprövas |
|---|---|---|---|---|---|---|
| K1 Fjärrberäkning ändrar förtroendegränsen |  |  |  |  |  |  |
| K2 Hårdvarukravet byts mot nätberoende |  |  |  |  |  |  |
| K3 Ökad AI-tillgång antas betyda bättre lärande |  |  |  |  |  |  |

Tillåtna beslut: **åtgärda**, **acceptera medvetet**, **väntar**.

Låg sannolikhet är inte skäl att acceptera. En irreversibel eller samhällspåverkande risk kräver ett skäl som namnger vilka som drabbas och om det går att återställa. Allvarlighet väger tyngre än sannolikhet.

## Återprövning

Öppna granskningen igen när:

- [ ] en invändning ska stängas (kräver en människa med skäl)
- [ ] nya eller ändrade dokumentrader tillkommer
- [ ] ett test har ett observerat utfall med bevarat underlag
- [ ] förutsättningarna för piloten ändras (version, omfattning, grupp)

Nästa omprövningsdatum: __________
