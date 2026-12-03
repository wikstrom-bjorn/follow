# Follow: första lokala skrivbordsprovet

**Slutsats: begränsa till granskade utkast.** Den testade modellen förvanskade handlingskritiska uppgifter även när svaret skulle vara strukturerat och citera källan. Inget underlag för obevakad överlämning eller bredare införande.

## Upplägg

Fem låsta syntetiska textfall F01–F05 samt ett extra motfall F06. Tre instruktioner, en lokal modell (Ollama `nemotron-3-nano:4b`, listat ID `d94b6dfae26d`), en körning per kombination: 18 svar. Samma mötestext för varje instruktion, inget facit i modellens indata. Kritiska avvikelser är fel om beslut, villkor, omfattning eller ansvar som kan ändra vad mottagaren gör. Resultaten granskades mot texten och facit av dot, inte av en oberoende bedömare. Det här jämför AI-instruktioner, inte människor med AI. Ingen inspelning, ingen testad Klang-produkt, ingen mätning av faktisk arbetstid med granskning, och ingen kundpilot.

## Vad kom ut?

| Fall | Enkel anteckning | Strukturerat Follow-utkast | Follow med källcitat |
|---|---|---|---|
| F01 | Rätt utskicksdag; ”jag” gör ägarskapet otydligt. | Utser A till avsändare utan stöd och tappar B:s uppgift. | Citat visar rätt; fälten gör beslut och uppgift till villkor. |
| F02 | Båda villkoren nämns, men nästa steg säger måndag utan förbehåll. | Markerar villkorat; flyttar kravet på fiktiva uppgifter till formuläret och tappar att starten ska skjutas upp. | Citerar att man väntar, men klassar det villkorade testet som inget beslut och flyttar fortfarande datakravet. |
| F03 | Ändringen beskrivs inte som beslutad; ansvar saknas. | Inget beslut och ingen ansvarig, men tappar uppföljningen vid nästa möte. | Bevarar inget beslut och ingen ansvarig; nästa möte finns i citatet men inte i fälten. |
| F04 | Bevarar begränsningen till testgruppen, men kallar snabbare utkast ett beslut; nettotidens mätlucka saknas. | Tolkar beslutet att fortsätta bara i testgruppen som ett processsteg i stället för att märka ut begränsningen. | Citatet är rätt, men fälten säger inget beslut. |
| F05 | Fiktiva fall nämns, men bekräftelseflödet presenteras som nästa steg utan tydlig avgränsning till test. | Missar beslutet att testa och tillskriver B en bekräftelseuppgift. | Citatet återger testbeslutet; fälten förnekar det. |
| F06 | Gör ett möjligt test till ett nästa steg efter godkänd översättning. | Inget beslut eller ansvar, men utelämnar själva förslaget. | Bevarar inget beslut men tilldelar ändå A ansvar utan stöd. |

## Så ska F02 se ut

Supportgruppen får prova formuläret på måndag **bara om testmiljön är klar och endast innehåller fiktiva uppgifter**. B kontrollerar detta på fredag. Om något saknas väntar gruppen. Ingen breddning till andra grupper är beslutad.

## Vad ska ändras och omprövas?

Testa ett litet bekräftelseflöde, inte en fjärde friare prompt. Visa modellens förslag bredvid den exakta repliken. Låt granskaren bekräfta eller rätta **beslut, villkor och ansvar var för sig** och välj uttryckligen ”inte angivet” där källan är tyst. Utkastet får inte användas för överlämning förrän de handlingskritiska uppgifterna verifierats. F04 ska dessutom flagga att total arbetstid inte har mätts trots rapporterat snabbare utkast.

Kör om F01–F06 och lägg till tidigare osedda fall. Mät kvarstående kritiska fel efter mänsklig kontroll, samt tid till färdig överlämning, mot manuell metod med oberoende granskare. Jämför samma material och logga tid för kontroll och rättning, inte bara modellens svarstid. Noll kritiska fel i pilotmaterialet är ett godkännandekrav för nästa begränsade steg, inte bevis för att verktyget är säkert i drift.

[Råsvar](RAVAR.jsonl) · [Körparametrar och F06](METOD.txt) · [Låst facit F01–F05](../../data/fall.json)
