# Follow: hårda ramar för scenarioworkshopen

Teamet får bygga och korrigera kartan. Follow får ifrågasätta kartan. Ingen av dem får ändra evidensstatus genom att bara formulera ett övertygande svar. Källor, teamuppgifter, hypoteser och beslut har separata fält och historik.

| Steg | In → ut | Stoppa eller be om komplettering när … |
|---|---|---|
| 1. Avgränsa | Bolag, produkt, version, faktisk användning och beslut → en daterad produktkarta. Kartan anger också nuläge, mål, användare, indirekt berörda och beroenden. | Version, syfte eller beslutsomfattning saknas. Okänd fakta markeras; den får inte fyllas i på gissning. |
| 2. Intervjua | Källor, teamets uppgifter och luckor → riktade följdfrågor och svar med avsändare. Fråga vem som inte syns, vem som får merarbete, hur reservvägen faktiskt fungerar och vad som inte mäts. | Frågan utgår från en funktion som inte belagts eller redan besvarats; ställ om frågan. Ett uteblivet svar är inte ett ja. |
| 3. Korrigera kartan | Tillägg, rättelser, invändningar och egna scenarier → versionsbunden historik. Visa uppgiftens tidigare och aktuella lydelse. | En rättelse försöker skriva över ett dokument eller en invändning saknar skäl. Källkonflikten syns som öppen tills den utretts. |
| 4. Generera | Kartan och ändringen → olika orsakskedjor, nyttor och risker över tid för individ, bolag, ekosystem och samhälle. Märk vilket scenario som kom från teamet, Follow eller en analogi. | Stöd saknas för ett påstående som presenteras som produktfakta. Analogier och förslag får endast användas som hypoteser. Tre scenarier med samma mekanism räknas inte som tre. |
| 5. Försök motbevisa | Scenariokort → oberoende granskning av källans innehåll, orsakskedjan och vad alternativet ändrar. | Källan inte stödjer påståendet, provet mäter fel sak eller en relevant grupp saknas. Skicka tillbaka kortet eller lämna frågan öppen. |
| 6. Besluta | Motprov med jämförelse, mätvärde och kriterium som fastställts före mätning → beslut med ägare och skäl. | Kriterium, underlag eller behörig ägare saknas. Ett AI-kort kan inte sätta `Solved` eller godkänna breddning. En överstyrning ändrar inte fyndstatus. |
| 7. Följ upp | Ändrad version, användning eller betydelsefull omvärld → berörda antaganden, tidigare omprov och nya scenarier. | Ett gammalt godkännande riskerar att återanvändas för en annan omfattning. Skapa en ny revisionspost i stället för att ändra historiken. |

## Vad prototypen kontrollerar

Prototypen prövar steg 2–4 på ett fiktivt underlag. Den kontrollerar svarsformat, att käll-ID:n finns i dokumentlagret, att teamuppgifter inte får fylla dokumentfältet, att originalet bevaras vid rättelse och att invändningar med skäl förblir öppna. Dokumentrader kopieras från låst indata, inte från ett AI-citat. Kortet är alltid ett **ej verifierat utkast**. Den kontrollerar **inte** om en giltig rad verkligen stödjer tolkningen, om testet skiljer förklaringarna åt eller om beslutsvillkoret är rimligt. Steg 5–7 är krav för en framtida produkt, inte implementerade i provet.

## Kör lokalt

Från projektroten: `python3 pilot/scenarioworkshop/workshop.py --manual-demo` för det genomförda handgranskade provet. För egen granskning av demofallet, använd `--interactive`. Programmet visar kartan och följdfrågorna och tar sedan en JSON-lista på en rad. [Demoindata](pilot/scenarioworkshop/DEMO.json) visar formatet för `add`, `correct`, `dispute` och `propose`. Kör bara på fiktiva data i det här provet.
