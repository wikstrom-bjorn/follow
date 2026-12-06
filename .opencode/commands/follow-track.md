---
description: Följ en projektmapp över tid (intake, reviews, liggare)
agent: follow
---

Följ projektmappen $ARGUMENTS (standard: nuvarande mapp) med MCP-verktyget
`follow_track`.

Om provider/modell angetts, skicka dem; annars `provider = "auto"` (SubQ om
`SUBQ_API_KEY` finns, annars lokal modell). Säg vilken modell som användes.
Om verktyget svarar att intake
skapades: granska utkastet, fyll bara i det som faktiskt är dokumenterat
(DOK) eller teamets uppgift (TEAM), lämna resten OKÄNT, och kör om.

Visa sedan briefens sökväg, scenarierna och vad som ändrades mot föregående
granskning om det finns fler än en.
