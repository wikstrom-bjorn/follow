# Lokal Follow-utvärdering: Aula cloud GPU

**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-01`  
**Granskare:** Codex  
**Datum:** 2026-12-06  
**Status:** lokal processkontroll genomförd med handskriven svar-fixture; riktig modellkörning blockerad.  
**Extern åtgärd:** ingen. Ingen kontakt, kommentar, PR eller publicering.

## Syfte och scope

Pröva om Follow kan göra en öppen feature request till en spårbar intake och beslutssida utan att behandla önskemålet som ett beslutat projekt. Caset är [Aulas issue #98](https://github.com/luumlabs/aula/issues/98), ett användarförslag om cloud GPU-stöd. Granskningen avser endast det föreslagna förändringsspåret. Ingen kod eller driftmiljö har granskats.

Issueförfattaren föreslår VRAMfarm men säger också att en enklare tjänst kan användas. Därför är den underliggande förändringen här “enklare åtkomst till remote GPU”, inte ett fast krav på VRAMfarm. Som alternativt spår noterades issue #96 om att minska belastningen på mindre lokala GPU:er.

## Process och provenance

1. Läste routing för Follow-piloten och Follows README, produktkrav, metod och granskningsflöde.
2. Hämtade och kontrollerade Aulas README, privacy policy, issue #98, kommentaren på #98 och issue #96. Källor och vad de faktiskt stöder finns i [KALLOR.md](KALLOR.md).
3. Skapade Follow-intake från den lokala frågebatterimallen och fyllde endast svar som gick att knyta till dessa källor. Issueförfattarens förslag märktes som dokumenterat att förslaget finns, inte som teamets plan.
4. Intakeutfall: **9 DOK, 0 TEAM, 28 OKÄNT** av 37 frågor. De många okända svaren är väntade: issue är inte en specifikation och källorna redovisar inte en cloud-arkitektur.
5. Försökte köra normal granskning med `python3 follow.py review ... --provider ollama --model qwen3.5`. Körningen stoppades av miljön med `Operation not permitted` mot `127.0.0.1:11434`; även `ollama list` stoppades på samma socket. `SUBQ_API_KEY` saknas, så ingen extern modell begärdes.
6. För att pröva den lokala behandlingskedjan kördes `run_fixture.py`. Skriptet injicerar handskrivna svar i `follow.run_review`; det är en **fixture**, inte en modell. Follows kortvalidering godtog tre kompletta kort med dokumentreferenser och briefbyggaren skapade en brief med tre scenarier, tre pre-mortem-poster och de 28 okända frågorna.
7. Granskade scenarierna manuellt mot källregistret. Ingen testidé är körd på Aula och inget utfall har observerats.

## Vad testet visar

### FACT — verifierat i lokala artefakter och källor

- Intake- och briefkedjan bevarar skillnaden mellan dokumenterade uppgifter och okända frågor.
- Den handskrivna fixture-körningen passerade Follows schemas-, referens- och sifferkontroll och gav tre kort samt en beslutssida.
- Aulas policy säger att kursmaterial och relaterade studieuppgifter lagras lokalt, medan det AI behöver för en uppgift skickas till vald AI-leverantör. Den säger inget specifikt om en framtida GPU-värd.
- Issue #98 är ett användarförslag, inte belägg för att Aula har valt en leverantör eller beslutat att bygga funktionen.
- Issue #96 beskriver ett annat förslag för användare med begränsad lokal hårdvara: minska belastning och samtidighet.

### INFERENCE — användbara frågor som Follow-spåret bör pröva

- Cloud GPU skapar ett nytt dataflöde att specificera: vilken payload lämnar klienten, vem kan se den, vad loggas och hur raderas det? Risken beror på arkitekturen; källorna visar inte att data faktiskt loggas eller läcker.
- Tillgänglighet till större modeller kan öka samtidigt som användaren måste förstå konton, instansstatus, avstängning, nätverk och kostnad. Det kan flytta inträdesbarriären från hårdvara till setup och löpande administration.
- “Visa timkostnad” och “stoppa instans” finns i förslaget, men kostnadstak, automatisk avstängning och betalningsansvar är obesvarade designfrågor.
- Förslaget om remote GPU bör jämföras med det alternativa lokala optimeringsspåret i issue #96. Annars kan man anta att mer hårdvara är enda vägen till bättre tillgänglighet.
- “Hardware-independent” är förslagsställarens ambition, inte ett visat utfall. Nätverksåtkomst, providerberoende och användarens betalningsmöjlighet kan bli nya villkor.

### HYPOTHESIS — tre fixture-scenarier

1. **Datagränsen flyttar med GPU:n.** Testidé: kör samma syntetiska kursuppgift lokalt och via cloud; inspektera payload, serverloggar, åtkomst och radering, samt jämför svarskvalitet.
2. **En aktiv instans fortsätter kosta.** Testidé: jämför manuell och föreslagen automatisk avstängning; mät aktiv tid, kostnad, avbrott och om användaren såg och bekräftade kostnaden.
3. **Molnvägen blir enda vägen som fungerar.** Testidé: koppla från nätet och jämför med dokumenterad lokal reserv; mät om uppgiften kan fortsätta och om kursläge återställs.

Fullt formatterad fixture-brief finns i [brief-fixture.md](brief-fixture.md). Den är inte modellgenererad, inte ett beslut och inte ett testresultat för Aula.

## Bedömning av Follow som verktyg

Den lokala kedjan är användbar för att synliggöra att ett tunt issue-underlag lämnar många frågor öppna och för att göra källbundna scenarier med testförslag. Det viktigaste metodkravet är att inte låta briefen glida från “användare föreslår” till “Aula planerar”.

Den här körningen ger **ingen evidens om modellkvalitet**: ingen faktisk modell genererade frågor, scenarier eller pre-mortem. Den visar endast att intake-/validerings-/briefkedjan kan ta emot en korrekt strukturerad fixture. Den bevisar inte att fixture-scenarierna är nya jämfört med en mänsklig baseline eller att de skulle hjälpa Aulas underhållare.

## Föreslaget nästa lokala steg

När Ollama kan nås i avsedd lokal körmiljö: kör samma intake genom en riktig modell utan fixture, spara råanrop och körresultat, och jämför varje scenario med denna manuella baseline. Räkna felaktiga påståenden, källmissar, saknade berörda grupper, distinkta mekanismer och hur konkret motprovet är. Håll fortfarande allt lokalt; kontakta inte projektet utan separat beslut.

## Artefakter

- [intake.md](intake.md) — svar med status och käll-URL:er.
- [brief-fixture.md](brief-fixture.md) — brief skapad ur fixture.
- [run_fixture.py](run_fixture.py) — reproducerar den lokala processkontrollen utan modell eller nätverk.
- [KALLOR.md](KALLOR.md) — källregister och proveniensgräns.

**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-01`  
**Granskare:** Codex  
**Status:** lokalt dokumenterat; modellkvalitetstest väntar på åtkomlig lokal Ollama-miljö.
