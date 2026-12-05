#!/usr/bin/env python3
"""follow-mcp – Follow som MCP-verktyg (stdio, JSON-RPC).

Gör Follow användbart från vilken MCP-klient som helst (OpenCode, Claude,
Codex) och från vilken modell som helst – lokal eller via API.

    python3 mcp_server.py

Verktyg:
  follow_intake   skapa ett intake-utkast för en projektmapp (git-spårade filer)
  follow_review   granska en ifylld intake och returnera briefen
  follow_track    granska och spara i projektets follow/-mapp med liggare

Kräver Python 3 och standardbiblioteket. Modell behövs bara för review/track
(Ollama lokalt eller SubQ via API).
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import follow as f  # noqa: E402

PROTOCOL_VERSION = "2024-11-05"

TOOLS = [
    {
        "name": "follow_intake",
        "description": "Skapa ett intake-utkast för en projektmapp. Läser git-spårade filer om det finns ett repo. Returnerar sökväg och antal ifyllda rader.",
        "inputSchema": {
            "type": "object",
            "properties": {"project": {"type": "string", "description": "Projektmappens sökväg"}},
            "required": ["project"],
        },
    },
    {
        "name": "follow_review",
        "description": "Granska en ifylld intake och returnera en beslutssida (brief) med scenarier, pre-mortem och riskbeslut.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "intake": {"type": "string", "description": "Sökväg till intake.md"},
                "provider": {"type": "string", "description": "ollama eller subq (valfritt)"},
                "model": {"type": "string", "description": "Modellnamn (valfritt)"},
            },
            "required": ["intake"],
        },
    },
    {
        "name": "follow_track",
        "description": "Granska en projektmapp och spara briefen i follow/reviews/ med en rad i follow/ledger.md. Skapar intake om den saknas.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "project": {"type": "string", "description": "Projektmappens sökväg"},
                "provider": {"type": "string", "description": "ollama eller subq (valfritt)"},
                "model": {"type": "string", "description": "Modellnamn (valfritt)"},
            },
            "required": ["project"],
        },
    },
]


def call_tool(name: str, args: dict) -> str:
    if name == "follow_intake":
        project = Path(args["project"]).expanduser().resolve()
        project.mkdir(parents=True, exist_ok=True)
        entries = f.survey(project, project.name)
        out = project / "intake.md"
        if out.exists():
            return f"{out} finns redan – redigera den i stället."
        out.write_text(f.render(entries, project.name), encoding="utf-8")
        filled = sum(1 for e in entries if e["status"] != "OKÄNT")
        return f"{out} ({filled}/{len(entries)} ifyllda som utkast – granska före review)"

    if name == "follow_review":
        text, summary = f.run_review(Path(args["intake"]).expanduser(), args.get("provider"), args.get("model"))
        return f"# {summary}\n\n{text}" if text else f"# avbruten: {summary}"

    if name == "follow_track":
        project = Path(args["project"]).expanduser().resolve()
        follow_dir = project / "follow"
        reviews = follow_dir / "reviews"
        reviews.mkdir(parents=True, exist_ok=True)
        intake = follow_dir / "intake.md"
        if not intake.exists():
            entries = f.survey(project, project.name)
            intake.write_text(f.render(entries, project.name), encoding="utf-8")
            return f"skapade {intake} – fyll i den och kör follow_track igen."
        text, summary = f.run_review(intake, args.get("provider"), args.get("model"))
        if text is None:
            return f"# avbruten: {summary}"
        today = date.today().isoformat()
        n = len(list(reviews.glob(f"{today}-*.md"))) + 1
        out = reviews / f"{today}-{n:02d}.md"
        out.write_text(text, encoding="utf-8")
        ledger = follow_dir / "ledger.md"
        if not ledger.exists():
            ledger.write_text(
                "# Liggare\n\n| datum | version | brief | underlag | scenarier | status |\n"
                "|---|---|---|---|---|---|\n", encoding="utf-8")
        scenarios = text.count("- **HYPOTES, ej verifierad**")
        with ledger.open("a", encoding="utf-8") as handle:
            handle.write(f"| {today} | {f.git_version(project)} | reviews/{out.name} | "
                         f"{summary.split(' → ')[0]} | {scenarios} | öppen |\n")
        return f"{out}\n# {summary}"

    return f"[okänt verktyg: {name}]"


def send(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def handle(request: dict) -> dict | None:
    method = request.get("method")
    req_id = request.get("id")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": req_id, "result": {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "follow", "version": "0.1.0"},
        }}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = request.get("params", {})
        try:
            text = call_tool(params.get("name"), params.get("arguments", {}) or {})
        except Exception as error:
            text = f"[fel: {error}]"
        return {"jsonrpc": "2.0", "id": req_id,
                "result": {"content": [{"type": "text", "text": text}]}}
    if method == "notifications/initialized":
        return None
    return {"jsonrpc": "2.0", "id": req_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"}}


def main() -> None:
    while True:
        line = sys.stdin.readline()
        if not line:
            break
        line = line.strip()
        if not line:
            continue
        try:
            response = handle(json.loads(line))
            if response is not None:
                send(response)
        except json.JSONDecodeError:
            pass
        except Exception as error:
            send({"jsonrpc": "2.0", "id": None,
                  "error": {"code": -32603, "message": str(error)}})


if __name__ == "__main__":
    main()
