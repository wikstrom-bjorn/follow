# Follow: första interaktiva scenarioworkshopen

## Utfall

**Teamets medverkan och källspärrarna fungerar i den lokala demonstrationen. Självständig modellgenerering blev inte godkänd.** Inga riktiga användare deltog. Demokorten skrivna och kontrollerade av dot visar flödet, inte att modellen presterade bra eller att någon produktpåverkan har mätts.

- Det interaktiva terminalprovet tog emot fyra förskrivna teamhändelser: tillägg av berörd grupp, rättelse av användarkartan, invändning mot en risk och ett eget scenario. Den ursprungliga uppgiften bevarades; rättelsen pekades ut. Dokumenttexterna var identiska före och efter.
- Demokorten före och efter använder samma underlag. Efter teamets tillägg tillkom ett konkret motprov: jämför 24 timmars svarsfönster med ett längre fönster, mät användbara accepterade tider per arbetsschema och följ bolagets fyllnadsgrad separat. Spår: teamförslag E4, design D2 och pilotmått D3.
- Teamet ville stryka risken eftersom boende kan ringa. Invändningen förblev öppen. Att ringa och att kunna bekräfta samma erbjudna tid är två olika saker. Motprovet jämför telefon och app för identiska erbjudanden och kontrollerar om samma reservation faktiskt uppstår. Spår: E3, D1 och D2.
- Fem kontrolltester gick igenom: rättelser bevarar historik, invändningar kräver skäl och förblir öppna, dokument kan inte skrivas över, team-ID och okända ID får inte fylla källfältet, och källtexter hämtas ur underlaget i stället för att hämtas ur modellsvaret.

## Där modellprovet föll

1. Nemotron gav ett strukturellt ofullständigt kort i första försöket. Med explicit svarsformat blev det fortfarande fel: modellen blandade team-ID:n och dokument-ID:n. Den hittade också på trösklar, vilket visar att ett korrekt format inte betyder att innehållet håller.
2. En körning med begränsade referensfält stoppades ändå för otillåtna ID:n. I den sparade loggen fyllde modellen även vissa sakfält med ID:n.
3. Den andra redan installerade lokala modellen, MiMo, upprepade samma ID i stället för att leverera ett komplett kort, tills anropet nådde längdgränsen. Inget av modellproven exporterade godkända scenariokort.

Spara därför den maskinella valideringen utanför modellen. Nästa tekniska prov bör separera modellens formulering av en hypotes från val och fastlåsning av källreferenser, testa ett kort i taget och låta en person bedöma om den valda raden faktiskt ger stöd. Det behövs också ett användarprov med ett riktigt team innan vi vet om intervjun hjälper.

## Återskapa provet

Från projektroten: `python3 pilot/scenarioworkshop/workshop.py --manual-demo` för det förskrivna, handgranskade flödet. Lägg till `--interactive` för att själv svara med en JSON-lista i terminalen. Det handgranskade demot förutsätter alla fyra teamhändelser enligt demoindatan så att kortens länkar är giltiga. Kör utan `--manual-demo` för ett lokalt modellprov; det kan stoppas på format eller källkrav.

[Hårda ramar](../../SCENARIOWORKSHOP.md) · [Förhandskriterier](KRITERIER.md) · [Genomförd terminalkörning](KORD_MANUELL_DEMO.json) · [Nemotron stoppad](BLOCKERAD_NEMOTRON.log) · [MiMo stoppad](BLOCKERAD_MIMO.log)
