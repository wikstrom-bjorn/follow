# Follow i OpenCode

Follow är ett MCP-verktyg, så agenten kan vara gränssnittet. Det här repot
innehåller en färdig OpenCode-profil:

| Fil | Vad |
|---|---|
| `.opencode/opencode.json` | MCP-servern `follow` (lokal, `python3 mcp_server.py`, `protocol: legacy`) |
| `.opencode/agents/follow.md` | Agenten `follow` med metodens regler |
| `.opencode/commands/follow-intake.md` | `/follow-intake` |
| `.opencode/commands/follow-review.md` | `/follow-review` |
| `.opencode/commands/follow-track.md` | `/follow-track` |
| `.opencode/commands/follow-serve.md` | `/follow-serve` |

## Använd i det här repot

```sh
cd ~/Work/follow
opencode
```

```text
/follow-track .
/follow-review follow/intake.md
/follow-serve .
```

Konfigurationen laddas automatiskt från `.opencode/`.

## Använd i andra projekt

Lägg MCP-servern globalt med en absolut sökväg:

```sh
opencode mcp add follow --global -- python3 ~/Work/follow/mcp_server.py
opencode mcp list
```

Kopiera agenten och kommandona om de ska finnas i alla projekt:

```sh
mkdir -p ~/.config/opencode/agents ~/.config/opencode/commands
cp .opencode/agents/follow.md ~/.config/opencode/agents/
cp .opencode/commands/follow-*.md ~/.config/opencode/commands/
```

## Modeller

Provider och modell skickas som argument till verktygen, inte som ett inbyggt
antagande:

- `provider = "auto"` (rekommenderat): `subq` om `SUBQ_API_KEY` finns, annars
  `ollama`.
- lokalt: `provider = ollama`, `model = qwen3.5`
- SubQ: `provider = subq`, `model = subq-savant-1.4`

Starta OpenCode från ett skal där miljön är laddad
(`set -a; source ~/Work/.env; set +a`), annars ser MCP-servern ingen nyckel och
`auto` väljer lokal modell. Briefens huvud visar vilken modell som användes.

Modellen skrivs in i briefen. Samma Follow-version, intake och modell ska ge
samma granskning – därför pinnas modellen per version i stället för att bytas
tyst.

## Granskningsytan

```sh
python3 serve.py --project .
```

Öppna <http://127.0.0.1:8765/>. Där finns intake, körning, briefs, liggaren
och en diff mellan två granskningar. Bara localhost.
