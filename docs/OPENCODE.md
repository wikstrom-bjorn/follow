# Follow in OpenCode

Follow is an MCP tool, so the agent can be the interface. This repository
contains a ready OpenCode profile:

| File | What |
|---|---|
| `.opencode/opencode.json` | The MCP server `follow` (local, `python3 mcp_server.py`, `protocol: legacy`) |
| `.opencode/agents/follow.md` | The `follow` agent with the method's rules |
| `.opencode/commands/follow-intake.md` | `/follow-intake` |
| `.opencode/commands/follow-review.md` | `/follow-review` |
| `.opencode/commands/follow-track.md` | `/follow-track` |
| `.opencode/commands/follow-serve.md` | `/follow-serve` |

## Use it in this repository

```sh
cd ~/Work/follow
opencode
```

```text
/follow-track .
/follow-review follow/intake.md
/follow-serve .
```

The configuration loads automatically from `.opencode/`.

## Use it in other projects

Add the MCP server globally with an absolute path:

```sh
opencode mcp add follow --global -- python3 ~/Work/follow/mcp_server.py
opencode mcp list
```

Copy the agent and commands if they should be available everywhere:

```sh
mkdir -p ~/.config/opencode/agents ~/.config/opencode/commands
cp .opencode/agents/follow.md ~/.config/opencode/agents/
cp .opencode/commands/follow-*.md ~/.config/opencode/commands/
```

## Models

Provider and model are arguments to the tools, not a built-in assumption:

- `provider = "auto"` (recommended): `subq` if `SUBQ_API_KEY` exists,
  otherwise `ollama`.
- local: `provider = ollama`, `model = qwen3.5`
- SubQ: `provider = subq`, `model = subq-savant-1.4`

Start OpenCode from a shell where the environment is loaded
(`set -a; source ~/Work/.env; set +a`), otherwise the MCP server sees no key
and `auto` picks a local model. The brief header shows which model was used.

## The review cockpit

```sh
python3 serve.py --project .
```

Open <http://127.0.0.1:8765/>. It has the intake, runs, briefs, the ledger, a
diff between two reviews, and a numbered PDF per review. Localhost only.
