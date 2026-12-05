# Follow: projektens pushback-funktion

**Huvudsyfte:** utmana ett projekt innan dess funktioner och kod blir svåra eller dyra att ändra. Follow bygger scenarier om hur projektet kan påverka individer, grupper, organisationer och samhälle, både nu och över tid, och hjälper teamet att omvandla scenarierna till konkreta tester, skydd eller designändringar.

Att köra kod i en kontrollerad miljö kan verifiera tekniskt beteende. Det kan inte ensamt visa vad beteendet innebär för människor eller bevisa framtida samhällseffekter. Follow ska därför skilja mellan källbelagda fakta, teamets uppgifter, hypoteser och observerade testresultat. [Produktkraven utifrån tjänstebeskrivningen](KRAV_FRAN_TJANSTEBESKRIVNING.md) styr vidare arbete. Mötesanteckningar var ett enskilt testobjekt, inte produktens avgränsning.

## Första användaren och behovet
**Hypotes:** ett projektteam är på väg att införa eller ändra en AI-funktion och behöver någon som prövar vad planen kan missa innan den låses, byggs vidare på eller breddas. Projektägare, utvecklare, berörda människor och den som fattar beslut kan vara olika personer.

**Jobbet:** förstå vilka som kan påverkas av projektet, hur en möjlig skada eller nytta kan uppstå, vilka antaganden scenarierna bygger på och vad teamet kan testa eller ändra innan nästa beslut.

## Produktens pushback-loop
1. **Avgränsa projektet och ändringen.** Beskriv avsedd funktion, mål, kontext och beroenden. När kod finns tillgänglig, koppla granskningen till den ändrade kodvägen och relevanta testmiljöer.
2. **Kartlägg berörda och antaganden.** Fråga vem som använder funktionen, vem som påverkas utan att använda den, vem som får nytta eller merarbete och vilka viktiga förutsättningar som är okända eller motsägelsefulla.
3. **Bygg olika scenarier.** Följ orsakskedjor genom normal användning, undantag, skala och tid. Ta med både möjlig skada och oväntad nytta. Använd analogier för att föreslå mekanismer som sedan måste prövas, inte som belägg.
4. **Knyt scenarier till tester och alternativ.** Kör kod endast i en avgränsad, kontrollerad testmiljö. Mät tekniskt beteende där det går; beskriv separat vilken observation i verklig användning skulle stödja eller försvaga scenariot. Föreslå motåtgärder och alternativ utan att framställa hypoteser som utfall.
5. **Ge teamet användbar pushback.** Visa känt underlag, antaganden, berörda, osäkerhet, föreslagna tester och vad som kan ändra beslutet. En människa står för rekommendation och beslut.
6. **Granska om när projektet ändras.** Knyt fynd till version och kontext. Ändrad funktion, målgrupp eller användning kan göra tidigare slutsatser inaktuella; bevara historiken och kör relevanta tester igen.

## Minsta spårbarhet
[Ticketstatusar och omprövning](TICKETS_OCH_OMPROV.md) specificerar två oberoende statusar, granskningshistorik och vilka ändringar som utlöser ny pushback och scenarioanalys.

Projekt-id · version/ändring · berörda grupper · orsakskedja · påstående · underlag med källa/fall-id · osäkerhet · föreslaget test · utfall · motåtgärd · ansvarig roll · datum för omprövning. En post kan börja som **uppgivet**, **hypotes** eller **okänt**. Bara ett observerat testutfall med bevarat underlag kan märkas **testat**. **Beslutat** betyder att någon tagit ställning, inte att frågan är empiriskt avgjord. Ändras förutsättningarna öppnas frågan igen.

## Första versionens gräns
Ett avgränsat användningsfall, en projektändring, en scenarioanalys och ett litet antal konkreta motprov. Prototypen kör inte godtycklig kundkod och scenarier är inte prognoser eller bevis på verklig påverkan. En människa står för rekommendation och beslut. Ingen autonom godkänning, ingen automatisk driftövervakning, ingen certifiering, ingen generell GDPR- eller AI Act-bedömning, ingen större plattform och inga otestade påståenden om tidsbesparing.
