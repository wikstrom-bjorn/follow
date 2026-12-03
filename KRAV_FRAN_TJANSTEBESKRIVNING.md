# Follow: från tjänstebeskrivning till produktkrav

**Follow omsätter granskningsarbetet mellan utveckling, införande och faktisk användning till ett återkommande arbetsflöde.** Det granskar produktens konsekvenser, inte bara AI:ns svar. Syftet är att hitta förbisedda nyttor, risker och utvecklingsvägar innan beslut är låsta, och att återpröva dem när världen eller produkten ändras.

Underlag: *Professionell positionering*, s. 11 och 14–20, samt *Innan ni skalar upp AI*, s. 1. Det förstnämnda är internt. Här återges endast metodens omsättning i produktkrav, inte intervjun eller personuppgifter. Arbetssättet är ännu inte empiriskt validerat.

| Steg | Vad Follow måste göra | Spårbar leverans |
|---|---|---|
| Se | Fråga vad tjänsten ska lösa, för vem, hur nuläget fungerar och vilken nytta som faktiskt utlovas. | Produktversion, mål, jämförelsealternativ. |
| Förstå | Rita samband mellan bolag, kunder, leverantörer, underleverantörer och berörda utanför kundrelationen. Sök exponering i båda riktningarna. | Ekosystemkarta med beroenden; uppgivet skiljs från belagt. |
| Utmana | Ställ följdfrågor vid luckor och motsägelser. Använd 5 varför för bärande antaganden; håll flera möjliga orsaker öppna. Bredda scenarierna, inte bara frågelistan. | Antaganderegister och scenariobibliotek med täckningsluckor. |
| Skapa | Använd bisociation för att ge uppslag, jämför med nuläge och alternativ utan AI. Bedöm risk och möjlighet separat på individ-, bolags-, ekosystem- och samhällsnivå. | Konsekvensmatris och testbara alternativ. |
| Följ upp | Dokumentera obesvarade invändningar, ägare och vad som skulle ändra beslutet. Versionsjämför, ompröva och följ observerade effekter efter införande. | Beslutsunderlag och versionsbunden åtgärds- och uppföljningslogg. |

## Hur scenarioanalysen ska fungera
[Scenarioworkshopens hårda ramar](SCENARIOWORKSHOP.md) beskriver hur teamet rättar kartan utan att ändra evidens eller stänga en risk utan skäl.


Generera flera **olika orsakskedjor**. Variera berörda grupper, normal användning, undantag, skala, tid, bortfall av beroende, incitament, låg sannolikhet med stor konsekvens, positiv överraskning och framgång på produktens egna mått. Fråga i varje scenariorunda vilka personer eller aktörer som saknas. Fortsätt så länge nya distinkta mekanismer ändrar bedömningen eller en viktig täckningslucka kvarstår. Redovisa avgränsningar; påstå aldrig att alla framtider täckts.

Per scenario: utlösare → mekanism → direkta, indirekta och fördröjda följder → vem vinner och vem betalar → underlag och motbelägg → alternativ → vad som kan mätas och vem som följer upp. Sannolikhet får stå som okänd; redovisa ändå exponering, konsekvens, upptäckbarhet, återställbarhet och spridning när det går. En möjlig samhällseffekt måste ha en namngiven mekanism och ska inte presenteras som belagd eller sannolik utan underlag. Osannolika eller till synes omöjliga scenarier används för att synliggöra vilka antaganden som skulle behöva ändras, inte som prognoser.

## Första godkännandekriterierna
För projektets uthålliga granskningsarbete, se [Ticketstatusar och omprövning](TICKETS_OCH_OMPROV.md). Följdsvar får inte stänga en invändning utan relevant underlag och omprov när det krävs.


- En intervju med luckor ger riktade följdfrågor, inte en ifylld berättelse.
- Analysen hittar minst en relevant framgångsparadox, en risk åt vartdera hållet i ekosystemet och en nytta som inte ingick i produktmålet, om caset stödjer det.
- Varje prioriterad konsekvens går att spåra till ett antagande och ett föreslaget test. Ogrundade fakta och trovärdigt klingande men omätbara rekommendationer underkänns.
- Ändrat påstående, designändring och observerad förbättring hålls isär. Vid ny version görs återprov och kontrolleras att risken inte flyttat. En människa står för beslutet.
- Provet körs på två olika produkter innan vi drar slutsatser om själva metoden. Det tidigare mötesprovet är ett delprov i tillförlitlighet, inte ett prov av dessa krav.

[Första scenariomatrisen, ett fiktivt exempel](SCENARIOEXEMPEL.md)
