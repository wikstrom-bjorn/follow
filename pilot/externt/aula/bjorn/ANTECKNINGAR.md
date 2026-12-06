# Mänskliga anteckningar – Aula #98

Allt nedan är **INFERENCE** av Björn, inte observationer och inte briefens
påståenden. Briefen finns i [brief.md](brief.md), underlaget i [intake.md](intake.md)
och körningen i [run.json](run.json).

## Vad briefen gjorde bra

- Höll issue #98 som teamuppgift (T1), inte som faktum.
- Tre rimliga scenariofamiljer: tillgänglighet, lokal drift, hybridläckage.
- Fångade kärnan: vilken data lämnar datorn, och vad händer med löftet
  "inget konto, ingen spårning".
- Pre-mortemen pekade på ärliga misslyckanden: att bryta kärnvärdena, att
  släppa ofärdigt, att glida från lokal till ständig molnanslutning.

## Vad briefen gjorde dåligt

- Testförslagen är inte körbara: "antal studenter jämfört med mängd data"
  blandar enheter.
- Paradox-fältet blev grumligt i scenario 1.
- Den blandar ihop "ingen analys" (telemetri) med "data lämnar datorn"
  (molntjänst) – två olika löften.
- Pre-mortem 2 föreslår ett test som motsäger själva funktionen.
- Den skiljer inte på att hyra en GPU-instans och att skicka prompter till en
  inferens-API-tjänst.

## Insikter till Aula om #98

1. **Förtroendegräns, inte bara dataflöde.** Att hyra en GPU-instans där Aula
   kör modellen själv är något annat än att skicka kursmaterialet till en
   inferens-API. I det första fallet ligger datan i "din" instans – men värden
   kan fortfarande komma åt disk och KV-cache. UI:t bör namnge läget: lokal
   modell, hyrd GPU eller inferens-API.
2. **Lokal standard, moln som uttryckligt val.** En enkel lista per uppgift:
   vad lämnar (kursfiler, frågor, modellsvar), vad lämnar inte (förlopp,
   inställningar, nycklar), vad gallras.
3. **README-löftet måste hållas eller ändras.** "Inget konto, ingen spårning"
   överlever BYO-nyckel/GPU. En hanterad VRAMfarm-account gör det inte.
   Första versionen bör vara BYO, annars måste README och PRIVACY ändras i
   samma PR.
4. **Kostnadschock är också skada.** Studenter är priskänsliga; timdebitering
   utan tak kan bli en ekonomisk skada. Budgettak, synlig kostnad och
   auto-stop.
5. **Mindreåriga studenter och upphovsrättat kursmaterial.** Lärarnas slides
   får inte skickas vidare utan att någon har tänkt på det. Kort policy, inte
   en kryssruta.
6. **Motprov innan beslut:**
   - Nätverksspårning av en full lektionsgenerering per läge (host, payload).
   - Offline-test: molnläget av → inga anrop till GPU-värden.
   - Döda molnet mitt i en körning: degraderar Aula ärligt?
   - Kan kontrollplanet läsa instansens disk? Test, inte antagande.
   - Budgettaket stoppar faktiskt en körning.
7. **Rekommenderat beslut:** ja till hyrd GPU som BYO-provider med tydlig
   märkning, nej till hanterade konton i v1, uppdaterade sekretessdokument i
   samma ändring.

## Vad det säger om Follow

- Första heuristiska intaken blev 0/37 för att frågorna är svenska och Aulas
  dokumentation engelsk – nyckelordsmatchningen är språkberoende.
- Efter en prioritetsfix fyllde en 8B-modell 5/37 enbart från README. Större
  kontext (Savant) hade kunnat läsa hela repot, men precisionen i briefen
  beror också på modellens resonemang.
- Nästa steg är att köra samma intake med `subq-savant-1.4` och jämföra
  brieferna mot en mänsklig bedömning, med `eval_models.py`.
