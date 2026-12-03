# Från projektgrund till validerad pilot

## 1. Skrivbordsprov: scenariometoden

Utgå från [produktkraven](KRAV_FRAN_TJANSTEBESKRIVNING.md). En första [scenariomatris](SCENARIOEXEMPEL.md) finns. Kör därefter en hel analys på ett annat produktcase med avsiktliga kunskapsluckor. Bedöm följdfrågor, orsakskedjor, täckning per aktör, alternativ och omprövning. De tidigare mötesproven är separata delprov, inte en produktvalidering.

Klart när en annan person kan bedöma om scenarierna leder till nya relevanta insikter och spåra vilka antaganden som bär slutsatserna.

## 2. Intervjua 5 pilotansvariga
Börja där det finns ett nyligen fattat eller kommande införandebeslut. Be om deras senaste faktiska process, vad som tog tid, vilka dokument de redan har, vem som äger beslutet och vad de hade svårt att följa upp. Undvik att pitcha under första halvan. Kommunprojekt och IT-partner är ingångshypoteser, inte bekräftade prospekt. Ingen kontakt har tagits och ingen lista med personuppgifter behövs.

Klart när: återkommande problem, befintliga alternativ och vem som kontrollerar budget har dokumenterats. Efter varje intervju jämför mot hypotesen att rapporten är mindre värdefull än återprövningen.

## 3. Pröva en manuellt assisterad pilot
En ansvarig, ett beslut, ett säkert avgränsat case och en uppföljning på en ny version. En version av beslutsunderlaget mot kundens vanliga arbetssätt är en bättre jämförelse än likes eller positiva kommentarer. Fråga vad underlaget ändrade och vad teamet skulle betala för att göra igen. Inga konfidentiella filer utan separat överenskommelse om åtkomst, lagring och radering.

## SOC 2-beredskap: delar och mål

**Status: planerat.** Målet är att Follow ska kunna visa att kontrollerna för en tydligt avgränsad tjänst fungerar i praktiken. Det här är Follows interna säkerhetsarbete, inte en produktfunktion som godkänner kunders AI-system. Ingen SOC 2-granskning är beställd och inga kontroller nedan markeras som uppfyllda genom den här planen.

| Del | Mål och klart när |
| --- | --- |
| 1. Avgränsning och dataflöde | Dokumentera en sida: var kundunderlag, modellprompter, resultat och loggar behandlas, vem som får åtkomst och vad driftleverantörer och kunder ansvarar för. Klart när driftform, systemgräns, leverantörer, lagring och radering är dokumenterade och beslutade för piloten. |
| 2. Kontroller före kunddata | Minsta möjliga behörighet, MFA för administratörer, skyddade hemligheter, kryptering, gallring och loggar utan råa kundunderlag. Extern modellåtkomst är avstängd som standard. Klart när kontrollerna är testade i pilotmiljön, inklusive att en kund inte kan läsa en annans underlag eller exporter om miljön är delad. |
| 3. Spårbarhet och löpande bevis | Sätt upp ett register med kontroll, ansvarig, test, frekvens och bevis. Spara exempel från åtkomstgranskning, godkänd release, återläsning av backup, incidentövning och verifierad radering. Klart när en annan person kan återskapa vad som kontrollerades, när och med vilket resultat. Bevara vem som godkände ett riskundantag, varför och för vilken version. Follow godkänner inte sina egna kontroller. |
| 4. Gap-analys och beslut om granskning | Efter val av driftform: utgå från Security och bedöm behovet av Confidentiality. Klart när tillämpliga krav och återstående gap har ägare och åtgärdsplan. Beställ oberoende granskning först när ett kundbehov motiverar det; avgör om Type 2 behövs innan vi beställer Type 1. |

**Nästa leverans:** en sida dataflöde och ett första kontrollregister. Inled med syntetiska data. Första acceptanstestet: med extern modellåtkomst avstängd lämnar inget kundunderlag pilotens godkända miljö via modellanrop, loggar eller telemetri. Dokumentera testmiljö, version och observerat resultat. Använd inte riktiga kundunderlag innan pilotens kontroller är verifierade och hanteringen är överenskommen.

Källor: [AICPA:s SOC-vägledning](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services/) och [Trust Services Criteria](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022).

## Bygggrind (interna hypoteser, inte marknadsbevis)
Bygg gränssnitt först när minst två intervjuer oberoende av varandra beskriver ett verkligt problem mellan pilot och omprövning, och minst en ansvarig vill pröva samma arbetsflöde på en riktig ny version. Testa betalningsvilja med ett konkret pilotförslag. Om ingen saknar återprövningen, om befintliga verktyg räcker eller om ingen äger budgeten: byt segment, förenkla eller lägg ned. Bygg inte för att en demo fick beröm.

## Prioriterad teknik först när grinden är uppnådd
Pröva först acceptansfallen i [Ticketstatusar och omprövning](TICKETS_OCH_OMPROV.md) på det andra produktcaset: särskilt hur ett tidigare granskat fynd öppnas igen när användningen ändras.

Versionslogg och evidenslänkar → anpassad intervju → export av beslut → jämförelse och återöppning. Ingen integration, autonom driftåtgärd eller omvärldsautomat innan kärnflödet har prövats.
