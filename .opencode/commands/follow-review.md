---
description: Granska en ifylld Follow-intake
agent: follow
---

Granska intake-filen $1 med MCP-verktyget `follow_review`.

Om $2 är angivet använder du det som `provider` (auto, ollama eller subq) och
$3 som `model`. Annars skickar du `provider = "auto"`: SubQ om
`SUBQ_API_KEY` finns, annars lokal modell.

Säg vilken modell som användes – den står i briefens huvud.

Sammanfatta briefen: vilka scenarier som rests, vilka som fortfarande är
hypoteser, öppna frågor och de motprov som föreslås. Märk aldrig något som
testat eller beslutat.
