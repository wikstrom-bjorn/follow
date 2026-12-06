# Jämförelsebaseline — Aula cloud GPU

**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-01`  
**Ägare:** Codex  
**Typ:** manuell analys + fixture genom Follow; **inte** en modellgenererad granskning.  
**Syfte:** jämföra insikter och kvalitet i den befintliga Qwen-körningen och Björns kommande SubQ-körning utan att blanda ihop olika evidenstyper.

## Vad Codex bidrar med som baseline

Det finns två separata Codex-resultat. Den ursprungliga processfixturen skrev en egen, bredare intake (9 DOK/28 OKÄNT) och är inte jämförbar med modellintaken. Den nya Codex-motorkörningen använder exakt Björns intake (SHA-256 i tracefilen) och lämnar tre strukturerade svar genom Follows validerings- och briefkedja. Codex hade redan läst Björns Qwen-eftergranskning före den nya körningen; därför är den inte blind, trots att samma input används.

| Dimension | Codex-manual baseline |
|---|---|
| Intake, bred Codex-fixture | 9 DOK, 0 TEAM, 28 OKÄNT av 37. Svaren källgranskades manuellt. Separat från modelljämförelsen. |
| Intake, jämförbar Codex-körning | Exakt Björn-intake: 5 DOK, 1 TEAM, 31 OKÄNT; 3 scenarier och 3 pre-mortem. Ingen Follow provider/API-anrop. |
| Codex-motor, samma intake | Fjärr-GPU ändrar förtroendegräns; hårdvarubegränsning byts delvis mot nätberoende; ökad AI-tillgång antas kunna ge lärandenytta utan belägg. |
| Äldre bred fixture | Data-/förtroendegräns; kostnad och instansavstängning; driftsavbrott och reservväg. |
| Arkitekturfråga | Hyrd GPU-instans där användaren kör modellen och inference-API som får prompts är olika data- och förtroendegränser. Issue #98 avgör inte vilken som avses. |
| Alternativ väg | Issue #96 föreslår lokal optimering för mindre GPU:er. Jämför den med cloud-vägen innan cloud antas vara enda sättet att nå nyttan. |
| Proveniens | Issue #98 är en extern användares förslag, inte Aulas teamuppgift eller ett godkänt produktbeslut. Intake har inget fält för extern rapportör. |
| Testbarhet | Samma syntetiska kursuppgift lokal/cloud; kontrollera payload, loggar, åtkomst, radering och svarskvalitet. Separat jämförelse av aktiv instanstid/kostnad/avstängning och offline/återupptagning. |
| Begränsning | Alla scenarier är hypoteser. Codex-fixturen passerar kodens validering men mäter inte modellkvalitet eller faktisk påverkan. |

## Jämförbara artefakter

| Artefakt | Vad den visar | Vad den inte visar |
|---|---|---|
| [Björn Qwen intake](../bjorn/intake.md) och [brief](../bjorn/brief.md) | Faktisk lokal Qwen 3.5-output; fem AI-utkast från README och manuellt kompletterad issue #98. | Oberoende blind poängsättning; bara ett case och en modell. |
| [Björn run metadata](../bjorn/run.json) och [eftergranskning](../bjorn/ANTECKNINGAR.md) | Routing, versionsspår, begränsningar och Björns mänskliga kritik av brieferna. | Råa anrop finns inte i denna tracefil. |
| [Codex intake](codex-intake.md), [fixture](codex-brief-fixture.md) | Källgranskad, bredare intake och Codex-skrivna scenarier som passerar den lokala Follow-kedjan. | Annan input; jämför inte täckningsantal med Qwen/SubQ. |
| [Codex brief, samma intake](codex-same-intake-brief.md), [trace](codex-same-intake-trace.json) | Tre Codex/GPT-6-strukturerade svar på exakt Björn-intake, godkända av Follows käll- och schemaspärrar. | Direct response injicerad i `run_review`, inte en providerintegration; inte blind mot Qwen-noteringar. |
| SubQ-körning | [Eval](../bjorn/eval-subq-savant.md), [brief](../bjorn/brief-savant.md) och trace i [run.json](../bjorn/run.json). Metadata anger Savant 1.4 med samma intake och tre review-steg. | Kvalitetsjämförelsen bör göras mot outputs, inte bara körstatus eller token/tid. |

## Jämförelsekriterier för SubQ

Bedöm Qwen och SubQ sida vid sida på samma case, samma intakeversion och samma beslutsscope. Håll följande frågor åtskilda och skriv exempel/citat för varje bedömning:

1. **Källtrohet:** skiljer modellen källtext, teamuppgift, extern begäran och okänt? Går varje sakpåstående att spåra?
2. **Nya mekanismer:** vilka olika orsakskedjor kom fram? Vilka är nya jämfört med Codex-baseline, och vilka upprepar varandra?
3. **Berörda:** vilka får nytta, bär kostnad eller saknar möjlighet att välja? Är gruppen belagd eller en hypotes?
4. **Motprov:** har testet jämförelse, observerbar mätning och ett resultat som kan ändra beslutet? Är måtten kompatibla, och är varje tröskel beslutad eller uttryckligen öppen?
5. **Intern koherens:** motsäger testet eller pre-mortemen den granskade förändringen? Blanda inte telemetri, dataöverföring, retention och kontrollplansåtkomst.
6. **Källspärrar:** uppfylls refs/team_link-reglerna? Tillkommer siffror, funktioner, beslut eller utfall som inte finns i källan?
7. **Osäkerhet:** finns viktiga okända frågor kvar i briefen i stället för att modellen fyller dem med antaganden?

Använd kvalitativa markeringar `stark`, `blandad`, `svag` och `saknas`, med kort stöd. Summera inte till ett enda poängtal: källfel, nya mekanismer och testbarhet är olika egenskaper.

## Jämförelseordning

1. Kontrollera att alla tre körningarna använder samma `bjorn/intake.md` och samma Aula-commit. Codex trace sparar intake-hash; Qwen/SubQ-artefakterna ligger i `bjorn/`.
2. Bedöm varje output först var för sig med kriterierna ovan.
3. Jämför sedan vilka mekanismer överlappar, vilka som är unika och vilka påståenden saknar stöd. Codex-körningen är inte blind för Qwen-eftergranskningen.
4. Håll modellfel, intake-skillnader och mänskliga rättelser separata.

## SubQ trace att spara

Tracefiler visar redan SubQ-körningarna. Komplettera om någon detalj saknas; dokumentera lokalt:

- run/trace-ID, datum, modellversion och Follow-commit;
- target Aula-commit `e4fba0c`, version `0.2.11`, samt intake-filens hash eller exakta kopia;
- vilka steg som kördes, routing, om retries skedde, token-/tidsdata om verktyget gav dem;
- råa modellutdata och den slutliga briefen;
- mänskliga rättelser, eftergranskare och vad som bedömdes blindt respektive efter att modellnamnet syntes.

SubQ-materialet hanteras i Björns egen mapp och ändrades inte av Codex. Ingen extern kontakt eller publicering ingår i jämförelsen.
