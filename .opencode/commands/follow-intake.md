---
description: Skapa Follow-intake för en projektmapp
agent: follow
---

Skapa ett Follow-intake för projektmappen $ARGUMENTS (standard: nuvarande mapp).

Använd MCP-verktyget `follow_intake` med `project` satt till mappen. Om
användaren ber om ett modellassisterat utkast, sätt `ai` = true och skicka
`provider`/`model` om de angetts – annars `provider = "auto"`.

Visa sökvägen, hur många rader som fylldes och vilka frågor som är OKÄNT.
Föreslå inte svar på dem – okunnigheten ska förbli synlig.
