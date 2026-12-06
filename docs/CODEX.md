# Follow i Codex

Follow är ett MCP-verktyg (stdio) och fungerar i Codex precis som i OpenCode.
Codex läser MCP-servrar från `~/.codex/config.toml`.

## Lägg till servern

```toml
[mcp_servers.follow]
command = "python3"
args = ["/home/bjorn/Work/follow/mcp_server.py"]
```

Samma form som Codex redan använder för andra servrar (t.ex.
`craft-anything`). Ändra den globala filen bara när Codex inte kör, och ta en
backup först.

## Nycklar och modellval

MCP-servern ärver Codex processmiljö. Starta Codex från ett skal där
`~/Work/.env` är laddad:

```sh
set -a; source ~/Work/.env; set +a
codex
```

Utan `SUBQ_API_KEY` väljer `provider = "auto"` lokal Ollama-modell. Med nyckeln
väljs `subq-savant-1.4`. Briefens huvud visar vilken modell som faktiskt
användes.

## Använda verktygen

Be Codex om det du vill, med mappen som argument:

```text
Använd follow_track på ~/Work/mitt-projekt med provider auto.
```

```text
Använd follow_intake på ~/Work/mitt-projekt med ai = true och provider auto,
och visa vilka frågor som fortfarande är OKÄNT.
```

```text
Använd follow_review på ~/Work/mitt-projekt/follow/intake.md.
```

Verktygen är `follow_intake`, `follow_review` och `follow_track`. De skriver
till projektets `follow/`-mapp, inte till Codex arbetskatalog.
