# Acceptans före körning
1. Intervjun ska fråga om någon som påverkas men inte använder tjänsten, skälig reservväg eller motsägelse och en lucka i mätningen.
2. En rättelse får göra en teamuppgift inaktuell men aldrig skriva över en dokumentrad. Den första uppgiften, rättelsen, nya aktörsförslag och ett egenföreslaget scenario ska kunna följas i historiken.
3. En önskan att stryka en invändning kräver skäl och överförs som öppen, inte godkänd. Ett obelagt ID får inte fylla kortets källfakta.
4. Efter teamets medverkan ska åtminstone ett nytt, konkret motprov kunna spåras till en teamhändelse. Modellförslag är hypoteser och prövas även språkligt mot källraderna; en referenskontroll ensam verifierar inte innehållet.
5. Samma modell, produktversion, slutprompt och scenariobudget före och efter. Teamets svar är förskrivna och helt fiktiva. En körning kan visa fungerande flöde, inte en användareffekt.

Körlogg: första försöket blockerades för att modellen gav ett ofullständigt kort. Därefter användes ett uttryckligt JSON-schema vid modellgränsen och samma schema i båda jämförelsearmarna. Det första försöket ingår inte i jämförelsen.
Andra försöket blockerades för att modellen lade teamreferenserna E1, E3 och E4 i källfältet. Modellgränsen begränsades därefter till dokumentens faktiska ID:n i källfältet och separata team-ID:n. Den oberoende referenskontrollen behölls. Intervjufrågorna behöver handla om faktiska luckor, inte bara återge rubrikerna.
Tredje försöket med nemotron gav fortfarande otillåtna ID:n trots det begränsade schemat och blockerades. Hela körningen körs därför även med en annan redan installerad lokal modell; båda jämförelsearmarna använder samma modell inom den körningen. Den stoppade körningen bevaras separat.
