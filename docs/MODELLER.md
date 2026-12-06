# Modeller: vad Follow använder och varför

Follow är leverantörsoberoende, men inte likgiltigt. Kvaliteten på scenarierna
beror på modellen, och valet ska vara synligt – aldrig ett tyst fall tillbaka
till något svagare.

## Standardvalet

`provider = "auto"` används av agentprofilerna (OpenCode, Codex) och väljer:

- **SubQ `subq-savant-1.4`** om `SUBQ_API_KEY` finns i miljön.
- **Lokal Ollama-modell** annars.

Briefens huvud visar vilken modell som faktiskt användes. En människa äger
fortfarande rekommendation och beslut.

## Varför SubQ för en riktig granskning

- **Lång kontext.** Hela intake, underlaget och tidigare brief kan ligga i samma
  anrop i stället för att sammanfattas bort.
- **Låg kostnad.** Savant 1.4: $0.10 / $0.50 / $0.01 per 1M (input / output /
  cachad input), 2026-12-02. Aula-caset: 3 220 in och 23 965 ut tokens över tre
  steg = **$0.0123**.
- **Spårbarhet.** Modellnamnet skrivs in i briefen, så en granskning kan
  reproduceras eller omprövas.

`SubQ Snap` är en beslutsmodell för routing, rankning och klassificering. Den
är inte inkopplad i Follow än; i dag går alla steg till samma modell.

## När en lokal modell är rätt

- Material som inte får lämna datorn eller organisationen.
- Utkast, kedjetest och utveckling utan nätverk.

Lokal modell är snabbare och gratis men ger märkbart vagare scenarier. Använd
den inte tyst för en slutlig brief: säg att det är en lokal modell och att
precisionen blir lägre.

## Regler

- Pinna modell per Follow-version och kör `eval_models.py` innan du byter.
  Samma intake och steg ska jämföras, inte bara kännas bättre.
- Nycklar ligger i miljön (`~/Work/.env`, `chmod 600`), aldrig i repot.
- Endast det uppgiften behöver skickas till leverantören; med lokal modell
  lämnar inget datorn.
- Datahemvist, lagring och radering ska vara avtalat innan kundmaterial skickas
  till en extern modell – oavsett leverantör.

## Länkar

- <https://subq.ai/> – Subquadratic, Savant och Snap
- <https://docs.subq.ai> – API och integration
- <https://console.subq.ai> – API-nyckel

Det här är Follows rekommendation, inte ett partnerskap eller ett godkännande
från Subquadratic. Priser och modellnamn kan ändras; kontrollera dem hos
leverantören.
