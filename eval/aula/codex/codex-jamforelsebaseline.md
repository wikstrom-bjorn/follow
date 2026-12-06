# Jämförelsebaseline — Aula cloud GPU

**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-01`  
**Ägare:** Codex  
**Typ:** manuell analys + fixture genom Follow; **inte** en modellgenererad granskning.  
**Syfte:** jämföra insikter och kvalitet i den befintliga Qwen-körningen och Björns kommande SubQ-körning utan att blanda ihop olika evidenstyper.

## Vad Codex bidrar med som baseline

Codex skrev fixture-intake och scenarier manuellt utifrån den pinnade Aulakällan och issue #98. Fixture-kortens innehåll skrevs innan Codex läste Björns tidigare brief och anteckningar; denna jämförelsetext skrevs efteråt och är därför inte en blind utvärdering.

| Dimension | Codex-manual baseline |
|---|---|
| Intake | 9 DOK, 0 TEAM, 28 OKÄNT av 37. Svaren källgranskades manuellt. Detta är inte modellens täckning. |
| Scenariofamiljer | Data-/förtroendegräns; kostnad och instansavstängning; driftsavbrott och reservväg. |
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
| [Codex intake](codex-intake.md), [fixture](codex-brief-fixture.md) | Källgranskad intake och Codex-skrivna scenarier som passerar den lokala Follow-kedjan. | Ingen LLM-körning; jämför inte täckningsantal med modellens intake. |
| SubQ-körning | Lägg till länk/trace när Björn sparat körningen. | Tills den finns finns inget SubQ-resultat att bedöma. |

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

## SubQ trace att spara

När SubQ-körningen är klar, dokumentera lokalt:

- run/trace-ID, datum, modellversion och Follow-commit;
- target Aula-commit `e4fba0c`, version `0.2.11`, samt intake-filens hash eller exakta kopia;
- vilka steg som kördes, routing, om retries skedde, token-/tidsdata om verktyget gav dem;
- råa modellutdata och den slutliga briefen;
- mänskliga rättelser, eftergranskare och vad som bedömdes blindt respektive efter att modellnamnet syntes.

Ingen SubQ-utdata har lagts till här ännu. Ingen extern kontakt eller publicering ingår i jämförelsen.
