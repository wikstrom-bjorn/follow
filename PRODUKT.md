# Follow: produktbeskrivning

**Huvudsyfte:** analysera en produkts möjliga påverkan under många olika förutsättningar, inte enbart dess tekniska funktion. [Produktkraven utifrån tjänstebeskrivningen](KRAV_FRAN_TJANSTEBESKRIVNING.md) styr vidare arbete. Mötesanteckningar var ett enskilt testobjekt.

## Första användaren och beslutet
**Hypotes:** en pilotansvarig hos en organisation eller leverantör har ett AI-stöd som fungerar i en pilot. Inom kort behöver teamet avgöra om det ska breddas, begränsas/ändras eller pausas. Införandet kan börja med en funktion inom samma organisation. Vi testar både köpare och användare; de är inte säkert samma person.

**Jobbet:** när piloten ser lovande ut vill ansvarig veta vad som ännu inte testats, vem som får nyttan, vem som bär risken och vad teamet ska verifiera innan nästa beslut.

## Produktens loop
1. Avgränsa en tjänst, version och ett beslut. Beskriv hur arbetet görs utan produkten.
2. Ställ frågor och följ upp motsägelser, avgörande antaganden och okända svar. Blanda inte ihop ett teamuttalande med en observation.
3. Pröva scenarier: rutin, undantag, teknisk framgång med organisatorisk förlust och ett alternativ som kan skapa mer nytta. Använd bisociation för att föreslå idéer som testas, inte för att bevisa dem.
4. Redovisa nytta och risk separat per individ/grupp, organisation (inklusive leverantör och kund) och samhälle. Skriv vem som får nyttan och vem som bär kostnaden. Summera inte allt till ett enda betyg.
5. Leverera en sida: beslut, underlag, viktigaste osäkerhet, alternativ, föreslagna tester och ansvarig beslutsägare.
6. Registrera en ny version och vad som faktiskt ändrats. Kör om tidigare fall och lägg till ett nytt fall som försöker motbevisa förbättringen. I drift följer teamet resultat med förutbestämd signal för paus, omprövning eller återgång.

## Minsta spårbarhet
[Ticketstatusar och omprövning](TICKETS_OCH_OMPROV.md) specificerar två oberoende statusar, granskningshistorik och vilka ändringar som utlöser ny scenarioanalys.

Projekt-id · version · beslut · användargrupp · påstående · underlag med källa/fall-id · föreslaget test · utfall · ansvarig roll · datum för omprövning. En post kan börja som **uppgivet**, **hypotes** eller **okänt**. Bara ett observerat testutfall med bevarat underlag kan märkas **testat**. **Beslutat** betyder att någon tagit ställning, inte att frågan är empiriskt avgjord. Ändras förutsättningarna öppnas frågan igen.

## Första versionens gräns
Ett användningsfall, en första granskning, ett reviderat beslutsunderlag och en återprövning. En människa står för rekommendation och beslut. Ingen autonom godkänning, ingen automatisk driftövervakning, ingen certifiering, ingen generell GDPR- eller AI Act-bedömning, ingen större plattform och inga otestade påståenden om tidsbesparing.
