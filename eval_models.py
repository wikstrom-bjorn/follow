#!/usr/bin/env python3
"""Kör samma case genom flera modeller och jämför struktur, fel och kostnad.

    python3 eval_models.py --provider ollama --model qwen3.5
    python3 eval_models.py --case examples/serenata-de-amor/intake.md --repeats 2
    python3 eval_models.py --out eval.md --json eval.jsonl

Ett case är en ifylld intake (.md) eller en sparad körning/karta (.json).
Varje steg (questions, cards, premortem) mäts för sig: tid, tokens, fel och
ett grovt pris. Inget skrivs över i projektet; resultatet går till skärmen
eller till --out/--json.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import follow as f  # noqa: E402
import workshop  # noqa: E402

STEPS = ("questions", "cards", "premortem")
DEFAULT_CASE = HERE / "examples/serenata-de-amor/intake.md"

# USD per 1M tokens, SubQ Savant 1.4 (2026-12-02). Ändras här, inte utspridda.
PRIS = {"input": 0.10, "cached": 0.01, "output": 0.50}
SUBQ_PREFIX = "subq"


def load_case(path: Path) -> tuple[str, dict]:
    """(namn, produktkarta) från en intake eller en sparad körning."""
    path = path.expanduser()
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        for key in ("karta_före", "state", "karta_efter"):
            if isinstance(data.get(key), dict):
                name = data[key].get("case") or path.stem
                return name, data[key]
        raise ValueError(f"{path}: ingen karta_före/state/karta_efter")
    text = path.read_text(encoding="utf-8")
    entries = f.parse_intake(text)
    header = next((line for line in text.splitlines() if line.startswith("# Intake")), "")
    name = header.split("–", 1)[1].strip() if "–" in header else path.stem
    state, _ = f.build_state(entries, name)
    if not state["sources"] and not state["team"]:
        raise ValueError(f"{path}: inga DOK- eller TEAM-svar")
    return name, state


def cost(usage: dict | None) -> dict:
    """Räknar tokens och USD ur ett SubQ-usage. Lokala modeller ger nollor."""
    usage = usage or {}
    inp = int(usage.get("input_tokens") or 0)
    cached = int((usage.get("input_tokens_details") or {}).get("cached_tokens") or 0)
    out = int(usage.get("output_tokens") or 0)
    usd = ((inp - cached) * PRIS["input"] + cached * PRIS["cached"]
           + out * PRIS["output"]) / 1_000_000
    return {"input": inp, "cached": cached, "output": out, "usd": round(usd, 6)}


def available(provider: str, key_present: bool) -> bool:
    return provider != SUBQ_PREFIX or key_present


def run_step(step: str, state: dict):
    if step == "questions":
        return workshop.questions(state)
    if step == "cards":
        return workshop.cards(state)
    return workshop.premortem(state)


def items_of(step: str, value) -> int:
    if isinstance(value, list):
        return len(value)
    return 1 if value else 0


def run_case(state: dict, case: str, provider: str, model: str, steps: tuple[str, ...],
             repeats: int) -> list[dict]:
    """Kör stegen och returnerar en rad per steg och upprepning."""
    rows = []
    previous = (workshop.PROVIDER, workshop.MODEL, workshop.SUBQ_MODEL)
    try:
        workshop.PROVIDER = provider
        if provider == SUBQ_PREFIX:
            workshop.SUBQ_MODEL = model
        else:
            workshop.MODEL = model
        for repeat in range(1, repeats + 1):
            for step in steps:
                workshop.raw.clear()
                start = time.monotonic()
                row = {"case": case, "provider": provider, "model": model,
                       "repeat": repeat, "step": step}
                try:
                    value = run_step(step, state)
                    row.update(ok=True, items=items_of(step, value))
                except Exception as error:  # fel är data i en utvärdering
                    row.update(ok=False, items=0, error=f"{type(error).__name__}: {error}")
                row["seconds"] = round(time.monotonic() - start, 2)
                usage = None
                for raw in workshop.raw:
                    if raw.get("usage"):
                        usage = raw["usage"]
                row.update(cost(usage))
                rows.append(row)
    finally:
        workshop.PROVIDER, workshop.MODEL, workshop.SUBQ_MODEL = previous
    return rows


def summarize(rows: list[dict]) -> list[dict]:
    """En sammanfattning per case + provider + modell."""
    groups: dict[tuple, dict] = {}
    for row in rows:
        key = (row["case"], row["provider"], row["model"])
        group = groups.setdefault(key, {"case": key[0], "provider": key[1],
                                        "model": key[2], "steps": 0, "ok": 0,
                                        "seconds": 0.0, "usd": 0.0,
                                        "input": 0, "output": 0, "errors": []})
        group["steps"] += 1
        group["ok"] += 1 if row["ok"] else 0
        group["seconds"] += row["seconds"]
        group["usd"] += row["usd"]
        group["input"] += row["input"]
        group["output"] += row["output"]
        if not row["ok"]:
            group["errors"].append(f"{row['step']}: {row.get('error', '')}")
    return list(groups.values())


def render(rows: list[dict]) -> str:
    lines = [f"# Eval – {date.today().isoformat()}", "",
             "Samma case, samma steg, olika modeller. Fel är data, inte brus.", "",
             "| case | leverantör | modell | steg OK | tid (s) | in/ut-tokens | kostnad (USD) | fel |",
             "|---|---|---|---|---|---|---|---|"]
    for group in summarize(rows):
        errors = "; ".join(group["errors"])[:160] or "–"
        lines.append(
            f"| {group['case']} | {group['provider']} | {group['model']} | "
            f"{group['ok']}/{group['steps']} | {group['seconds']:.1f} | "
            f"{group['input']}/{group['output']} | {group['usd']:.4f} | {errors} |"
        )
    lines += ["", "## Per steg", "",
              "| case | modell | rep | steg | OK | poster | tid (s) | kostnad (USD) | fel |",
              "|---|---|---|---|---|---|---|---|---|"]
    for row in rows:
        lines.append(
            f"| {row['case']} | {row['model']} | {row['repeat']} | {row['step']} | "
            f"{'ja' if row['ok'] else 'nej'} | {row['items']} | {row['seconds']:.1f} | "
            f"{row['usd']:.4f} | {(row.get('error') or '–')[:120]} |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--case", action="append", metavar="FIL",
                        help="ifylld intake (.md) eller sparad körning (.json); kan upprepas")
    parser.add_argument("--provider", choices=("ollama", SUBQ_PREFIX, "both"), default="both")
    parser.add_argument("--model", action="append", default=[],
                        help="modellnamn; kräver en vald leverantör")
    parser.add_argument("--steps", default=",".join(STEPS),
                        help=f"kommaseparerade steg ur {', '.join(STEPS)}")
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--out", help="skriv markdown dit i stället för till skärmen")
    parser.add_argument("--json", dest="jsonl", help="skriv en rad per körning som JSONL")
    args = parser.parse_args()

    steps = tuple(s.strip() for s in args.steps.split(",") if s.strip())
    if not steps or any(s not in STEPS for s in steps):
        parser.error(f"steg måste vara bland {', '.join(STEPS)}")
    if args.repeats < 1:
        parser.error("--repeats måste vara minst 1")
    if args.model and args.provider == "both":
        parser.error("--model kräver --provider ollama eller --provider subq")

    providers = (["ollama", SUBQ_PREFIX] if args.provider == "both" else [args.provider])
    key_present = bool(os.environ.get("SUBQ_API_KEY"))
    skipped = [p for p in providers if not available(p, key_present)]
    providers = [p for p in providers if available(p, key_present)]
    if skipped:
        print(f"# hoppar över {', '.join(skipped)}: SUBQ_API_KEY saknas", file=sys.stderr)
    if not providers:
        print("# ingen leverantör kvar att köra", file=sys.stderr)
        return 2

    cases = [Path(c) for c in (args.case or [])] or [DEFAULT_CASE]
    rows = []
    for path in cases:
        case, state = load_case(path)
        for provider in providers:
            if args.model:
                model = args.model[0]
            else:
                model = workshop.SUBQ_MODEL if provider == SUBQ_PREFIX else workshop.MODEL
            print(f"# {case} · {provider} · {model}", file=sys.stderr)
            rows += run_case(state, case, provider, model, steps, args.repeats)

    text = render(rows)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(args.out)
    else:
        print(text)
    if args.jsonl:
        with Path(args.jsonl).open("w", encoding="utf-8") as handle:
            for row in rows:
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
