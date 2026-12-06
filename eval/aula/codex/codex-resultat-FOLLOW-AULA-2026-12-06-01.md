# Lokal Follow-utvärdering: Aula cloud GPU

**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-01`  
**Granskare:** Codex  
**Datum:** 2026-12-06  
**Scope:** Aula `0.2.11`, commit `e4fba0c`; feature request #98  
**Utfall:** en tidigare lokal Qwen-körning finns; Codex prövade den aktuella Follow-kedjan med lokal fixture, inte med modell.  
**Extern åtgärd:** ingen. Ingen kontakt, kommentar, PR eller publicering.

## Syfte

Pröva om Follow kan göra ett öppet featureförslag till spårbar intake och beslutssida utan att behandla önskemålet som ett beslutat projekt. Caset är [Aulas issue #98](https://github.com/luumlabs/aula/issues/98), ett användarförslag om cloud GPU-stöd. Ingen Aula-kod eller driftmiljö har granskats.

Issueförfattaren nämner VRAMfarm men säger också att en enklare tjänst kan användas. Därför är den föreslagna förändringen här “enklare åtkomst till remote GPU”, inte ett fast krav på VRAMfarm. Som alternativt spår finns [issue #96](https://github.com/luumlabs/aula/issues/96), som föreslår lägre lokal belastning för mindre GPU:er.

## Process och provenance

1. Läste routing för Follow-piloten och Follows README, produktkrav, metod och granskningsflöde.
2. Kontrollerade Aulas README och privacy policy vid commit `e4fba0c`, samt issue #98, dess kommentar och issue #96. Källornas räckvidd finns i [codex-kallor.md](codex-kallor.md).
3. Skapade en separat Codex-intake. Endast innehåll som kunde knytas till källor fylldes i. Issueförfattarens förslag märktes som dokumenterat att förslaget finns, inte som Aulas plan.
4. Codex-intake: **9 DOK, 0 TEAM, 28 OKÄNT** av 37 frågor.
5. Försökte köra normal granskning med Ollama/Qwen 3.5 i Codex-miljön. `follow.py review` och `ollama list` stoppades båda med `Operation not permitted` mot `127.0.0.1:11434`. `SUBQ_API_KEY` saknades; ingen extern modell begärdes.
6. Kördes därefter en handskriven fixture genom `follow.run_review`. Den prövade Follows schemas-, referens- och sifferkontroll samt briefbyggaren, utan modell eller nätverk. Resultatet är [codex-brief-fixture.md](codex-brief-fixture.md), inte ett LLM-utlåtande.
7. Kördes `python3 -B -m unittest test_eval_aula` och `python3 tools/verify_setup.py`; utfall redovisas nedan.
8. Första körningen av `test_eval_aula` misslyckades determinismkontrollen eftersom fixture-briefen fortfarande innehöll tidigare `main`-länkar medan intaken hunnit pinnas till `e4fba0c`. Fixture-briefen regenererades från den aktuella intaken; därefter passerade båda testerna.
9. Läste sedan det redan befintliga lokala Qwen-resultatet i [bjorn/](../bjorn/). Det är gjort av Björn, inte Codex, och redovisas separat från Codex-fixturen.

## Befintlig modellkörning från Björn

Den tidigare lokala körningen fyller den del som Codex-miljön inte kunde utföra:

- Trace-ID: `follow-aula-20261206-qwen35-01`.
- Follow-commit `97eaf66`; Aula `0.2.11`, commit `e4fba0c`.
- Heuristisk intake: 0/37 svar.
- AI-intake med lokal Ollama/Qwen 3.5: fem svar, alla från README. Issue #98 lades manuellt till som T1 före review.
- Review: tre scenarier och tre pre-mortem-poster, tre lokala modellsteg (questions, cards, premortem). Ingen SubQ/Savant-körning.
- Björns eftergranskning säger att modellen fångade relevanta scenariefamiljer och dataflödesfrågan, men att testerna inte var körbara, ett paradoxfält var grumligt och “ingen analys” blandades ihop med data som lämnar klienten. En pre-mortem föreslog ett lokal-only test som motsäger cloud-funktionen.
- Eftergranskningen pekar också på en central skillnad som issue inte löser: hyrd GPU-instans där användaren kör modellen kontra inferens-API som tar emot prompts. De är olika data- och förtroendegränser.

Se [run.json](../bjorn/run.json), [brief.md](../bjorn/brief.md) och [ANTECKNINGAR.md](../bjorn/ANTECKNINGAR.md). Dessa artefakter ändrades inte av Codex. Den befintliga briefen placerar issueförslaget som `TEAM`; i Codex-intaken valde jag `DOK` för att beskriva att en extern issue innehåller ett förslag och skrev attributionen uttryckligt. Follows nuvarande tre statusar har ingen särskild kategori för externt användarförslag; det är en metodfråga, inte bara ett intakefel.

## Codex-processkontroll

Fixture-körningen producerade **3 scenarier, 3 pre-mortem-poster och 28 öppna frågor**. Alla tre kort hade referenser till låsta D-rader; Follows validering godtog inga påhittade sifferuppgifter. Fixture-svaren skrevs av Codex och får inte räknas som modellens förmåga.

Verifiering:

- Första `python3 -B -m unittest test_eval_aula` — **1 fel**: determinismjämförelsen fångade en föråldrad brieffixture efter att källhänvisningarna pinnats om.
- Regenererade fixture-briefen med `codex-run-fixture.py`; andra `python3 -B -m unittest test_eval_aula` — **2 tester passerade**. Testerna kontrollerade deterministisk brieffixture och att briefen visar hypotesstatus, riskbeslut och intake-okändheter.
- `python3 tools/verify_setup.py` — **OK**: 12 källor, 5 syntetiska fall, giltiga länkar och spårbart körprotokoll med 2 körningar.

Detta är en kontroll av det lokala fixture-flödet och repots setup. Det är inte en testkörning av Aula eller av real-world påverkan.

## Samlad evidens och findings

### FACT

- Aulas policy vid den pinnade commiten beskriver att kursmaterial och studieuppgifter lagras lokalt, och att det AI behöver för en uppgift skickas till användarens valda AI-leverantör. Den specificerar inte en framtida cloud-GPU-väg.
- Issue #98 är ett öppet användarförslag, inte belägg för att Aula valt en leverantör eller beslutat att bygga funktionen.
- Issue #98 efterfrågar bland annat instanshantering, val av modeller och synlig timkostnad. Förslagsställaren säger att VRAMfarm inte är ett krav om en annan tjänst är enklare att sätta upp.
- Issue #96 beskriver ett separat förslag om att minska belastning och samtidighet för mindre lokala modeller.
- Björns Qwen-körning visar faktisk modelloutput för det här caset; den är en modellkörning på ett case, inte en blind eller oberoende kvalitetsbedömning.

### INFERENCE — relevanta granskningsinsikter

1. **Först skilja compute-host från inference-API.** Vem äger eller administrerar hyrd instans, vem kan komma åt minne/disk/loggar och vilken del av kursmaterialet lämnar klienten beror på arkitekturen. Källorna visar inte att data läcker eller loggas.
2. **Jämföra cloud med lokal optimering.** Issue #96 beskriver en alternativ förändring för samma hårdvarubegränsning. Testa om mindre kontext, lättare promptar och sekventiella anrop löser det aktuella användarbehovet innan remote GPU antas vara nödvändig.
3. **Tillgänglighet omfattar setup och kostnad.** Remote GPU kan sänka kravet på egen hårdvara, men fortfarande kräva konto/token, nätverk, modellval, instanshantering och kostnadsförståelse. Det är hypoteser att pröva, inte observerade hinder.
4. **Begreppen får inte blandas ihop.** “Ingen analys/spårning” handlar om telemetri. “Data lämnar datorn” handlar om payload till AI-leverantör eller fjärrvärd. En cloud-funktion ändrar inte automatiskt det ena till det andra.
5. **Statusfältet saknar extern rapportör.** Ett issueförslag är dokumenterat som ett förslag, men är inte Aulas teamuppgift och styrker inte att den rapporterade nyttan är representativ. Nuvarande `DOK`/`TEAM`/`OKÄNT`-intake behöver hantera den skillnaden uttryckligt.

### HYPOTHESIS — testbara scenarier

1. **Datagränsen flyttar med GPU:n.** Kör samma syntetiska kursuppgift lokalt och via remote GPU; inspektera payload, värd-/serverloggar, åtkomst och radering, och jämför svarskvalitet.
2. **En aktiv instans fortsätter kosta.** Jämför manuell avstängning med föreslagen automatisk avstängning; mät aktiv tid, kostnad, avbrott och om användaren såg och bekräftade kostnaden.
3. **Molnvägen blir enda vägen som fungerar.** Koppla från nätet och jämför med dokumenterad lokal reserv; mät om eleven kan fortsätta och om kursläge återställs.

Dessa är fixture-scenarier och testförslag. Inget test har körts på Aula.

## Bedömning av Follow

**Fungerade i evidensen:** intake och brief kan hålla många frågor öppna; källreferenser och schemafel spärras; modellen i Björns körning hittade relevanta ämnen som underhållaren kan granska vidare.

**Problem i evidensen:** Björns modellförslag var inte körbara test, blandade skilda begrepp och formulerade minst ett motprov som skulle blockera själva funktionen. Issueförslaget registrerades som TEAM i den tidigare intake-körningen, trots att förslagsställaren är extern. Codex-fixturen kunde bara kontrollera kodflödet, inte om modellen hade undvikit dessa brister.

**Slutsats:** Caset är användbart som tidig metodutvärdering eftersom det innehåller en verklig förändringsbegäran, tunn men relevant offentlig dokumentation och ett alternativt lokalt förbättringsspår. Evidensen räcker inte för att säga att Follow hjälper Aula eller att någon insight har ändrat projektets beslut.

## Nästa lokala steg

När Ollama kan köras i ordinarie lokal miljö: gör en ny Qwen-körning på en källgranskad intake, spara modellens råanrop och versionsuppgifter, och jämför resultatet med Björns brief och den manuella baseline. Bedöm falska påståenden, källmissar, distinkta mekanismer, berörda grupper och om testet faktiskt kan köras. Håll allt lokalt; extern kontakt kräver ett separat beslut.

## Artefakter

- [codex-intake.md](codex-intake.md) — källbunden intake, 9 DOK och 28 OKÄNT.
- [codex-brief-fixture.md](codex-brief-fixture.md) — handskrivna svar genom Follow-kedjan, ingen modell.
- [codex-run-fixture.py](codex-run-fixture.py) — reproducerar fixture-kontrollen lokalt.
- [codex-kallor.md](codex-kallor.md) — källregister och proveniensgräns.
- [codex-jamforelsebaseline.md](codex-jamforelsebaseline.md) — dimensionsrubrik för den kommande Qwen/SubQ-jämförelsen.
- [test_eval_aula.py](../../../test_eval_aula.py) — två lokala fixture-tester.

**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-01`  
**Granskare:** Codex  
**Status:** lokalt dokumenterat; ingen extern åtgärd utförd.

## Tillägg: Codex som motor på samma intake

Efter att SubQ-körningen fanns lokalt gjordes en separat Codex/GPT-6-körning
mot exakt samma intake som Qwen och SubQ. Detta är den relevanta jämförelsen
för modellernas insikter; den ursprungliga 9-DOK-fixturen ovan är fortsatt en
separat processkontroll.

- Run-ID: `CODEX-FOLLOW-AULA-2026-12-06-02`; Follow-commit `c80abe5`.
- Intake: `bjorn/intake.md`, SHA-256
  `362d51660e7d9aca92d68680971862c3bd8907f9597ff70687c819defd4127ee`;
  5 DOK, 1 TEAM, 31 OKÄNT.
- Codex skrev tre strukturerade svar. Dessa injicerades i `follow.run_review`
  för att använda Follows validerings- och briefkedja. Ingen Follow-provider,
  Ollama, SubQ eller API anropades. Det här är alltså inte en native
  providerkörning.
- Resultat: tre scenarier och tre pre-mortem-poster. Teman: förtroendegräns
  för fjärr-GPU, nätberoende som ersätter delar av hårdvaruhindret, samt att
  ökad AI-tillgång inte i sig belägger bättre lärande.
- Körningen är inte blind: Codex hade redan läst Björns Qwen-eftergranskning.
  Den visar jämförbar output på samma intake men är inte oberoende poängsatt.

Se [Codex brief](codex-same-intake-brief.md), [trace](codex-same-intake-trace.json),
[strukturerat svar](codex-same-intake-response.json) och
[jämförelsebaseline](codex-jamforelsebaseline.md). SubQ-artefakterna finns i
[Björn-mappen](../bjorn/brief-savant.md); de filerna ändrades inte här.
