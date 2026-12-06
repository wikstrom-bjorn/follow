# Follow in Codex

Follow is an MCP tool (stdio) and works in Codex the same way as in OpenCode.
Codex reads MCP servers from `~/.codex/config.toml`.

## Add the server

```toml
[mcp_servers.follow]
command = "python3"
args = ["/home/bjorn/Work/follow/mcp_server.py"]
```

The same shape Codex already uses for other servers (e.g. `craft-anything`).
Change the global file only when Codex is not running, and take a backup first.

## Keys and model choice

The MCP server inherits Codex's process environment. Start Codex from a shell
where `~/Work/.env` is loaded:

```sh
set -a; source ~/Work/.env; set +a
codex
```

Without `SUBQ_API_KEY`, `provider = "auto"` picks a local Ollama model. With
the key, `subq-savant-1.4` is used. The brief header shows which model was
actually used.

## Using the tools

Ask Codex for what you want, with the folder as the argument:

```text
Use follow_track on ~/Work/my-project with provider auto.
```

```text
Use follow_intake on ~/Work/my-project with ai = true and provider auto,
and show which questions are still OKÄNT.
```

```text
Use follow_review on ~/Work/my-project/follow/intake.md.
```

The tools are `follow_intake`, `follow_review` and `follow_track`. They write
to the project's `follow/` folder, not to Codex's working directory.
