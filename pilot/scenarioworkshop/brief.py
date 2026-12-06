"""En sida från en workshop-körning: beslut, underlag, osäkerhet, tester, ansvarig.

Kort från modellen är hypoteser. Briefen får aldrig märka dem som testade
eller beslutade – bara ett observerat utfall med bevarat underlag kan bli
"testat", och bara en människa kan fatta beslut.

    python3 brief.py KORNING.json [-o brief.md]
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

KIND = {
    "add": "tillägg (teamuppgift)",
    "correct": "rättelse (teamuppgift)",
    "dispute": "invändning (öppen)",
    "propose": "föreslagen mekanism",
}


def _refs(ids: list[str] | None) -> str:
    return ", ".join(ids or []) or "–"


def _section(title: str, rows: list[str]) -> list[str]:
    return [f"## {title}", ""] + rows + [""]


def build(result: dict) -> str:
    fore = result.get("karta_före") or {}
    efter = result.get("karta_efter") or {}
    kort = result.get("kort_efter") or []
    frågor = result.get("frågor") or []
    modell = result.get("modell") or "manuell"

    lines = [
        f"# Granskningsbrief – {fore.get('version', 'okänd version')}",
        "",
        f"**Fall:** {fore.get('case', '')}",
        f"**Datum:** {date.today().isoformat()} · **Modell:** {modell} · "
        f"**Generator:** {result.get('generator', '')}",
        "",
        "> Status i denna brief: dokumentrader är observerat material, teamets "
        "påståenden är uppgivna, scenarier är hypoteser. Inget här är testat "
        "eller beslutat.",
        "",
    ]

    lines += _section(
        "Beslut som briefen underbygger",
        [f"{fore.get('case', '')} Ansvarig beslutsägare: ______________________"],
    )

    ändringar = [
        f"- **{e['id']}** – {KIND.get(e.get('kind'), e.get('kind'))}: {e.get('text', '')}"
        + (f" _(motivering: {e['reason']})_" if e.get("reason") else "")
        for e in efter.get("events", [])
    ] or ["- Inga ändringar."]
    lines += _section(
        "Underlag",
        ["### Dokumentrader (låsta)", ""]
        + [f"- **{s['id']}** – {s['text']}" for s in fore.get("sources", [])]
        + ["", "### Teamuppgifter", ""]
        + [f"- **{t['id']}** – {t['text']}" for t in fore.get("team", [])]
        + ["", "### Ändringar under workshopen", ""]
        + ändringar,
    )

    scen = []
    for n, c in enumerate(kort, 1):
        scen += [
            f"### {n}. {c.get('title', '')}",
            "",
            f"- **HYPOTES, ej verifierad**",
            f"- Antagande: {c.get('assumption', '')}",
            f"- Möjlig effekt: {c.get('effect', '')}",
            f"- Möjlig nytta: {c.get('benefit', '')}",
            f"- Test: {c.get('test', '')}",
            f"- Beslutströskel: {c.get('decision', '')}",
            f"- Paradox (mått som förbättras medan skadan ökar): {c.get('paradox', '')}",
            f"- Kostnadsbärare: {c.get('kostnadsbarare', '')}",
            f"- Bisociation: {c.get('bikosiation', '')}",
            f"- Mekanism: {c.get('mekanism', '')}",
            f"- Tid: nära – {c.get('tid_nara', '')}; långt – {c.get('tid_lang', '')}",
            f"- Berörda: direkt – {c.get('direkt', '')}; indirekt – {c.get('indirekt', '')}; "
            f"tredje part – {c.get('tredje_part', '')}; samhälle – {c.get('samhalle', '')}",
            f"- Indikator: {c.get('indikator', '')}",
            f"- Motbevis: {c.get('motbevis', '')}",
            f"- Konfidens: {c.get('konfidens', '')} · Reversibel: {c.get('reversibel', '')}",
            f"- Referenser: {_refs(c.get('refs'))}"
            + (f" · teamrapport: {c['team_link']}" if c.get("team_link") else ""),
            "",
        ]
    lines += _section("Scenarier", scen or ["Inga scenarier."])

    obd = result.get("obduktion") or []
    obd_rows = []
    for n, o in enumerate(obd, 1):
        obd_rows += [
            f"### {n}. Antagen orsakskedja",
            "",
            f"- Orsak: {o.get('orsak', '')}",
            f"- Drabbade: {o.get('drabbad', '')}",
            f"- Tidig signal: {o.get('tidig_signal', '')}",
            f"- Test som hade fångat det: {o.get('test', '')}",
            "",
        ]
    lines += _section("Obduktion (pre-mortem) – antaget misslyckande",
                      obd_rows or ["Ingen obduktion i denna körning."])

    lines += _section(
        "Viktigaste osäkerhet",
        [f"- {q.get('topic', '')}: {q.get('question', '')}" for q in frågor]
        or ["- Inga följdfrågor genererades."],
    )

    lines += _section(
        "Föreslagna tester",
        [f"- {c.get('test', '')}" for c in kort if c.get("test")] or ["–"],
    )

    lines += _section(
        "Indikatorer att följa upp",
        [f"- K{n} {c.get('title', '')}: {c.get('indikator', '')} "
         f"(motbevis: {c.get('motbevis', '')})"
         for n, c in enumerate(kort, 1) if c.get("indikator")] or ["–"],
    )

    status = ["| id | post | status | underlag |", "|---|---|---|---|"]
    status += [f"| {s['id']} | dokumentrad | observerat | källa |" for s in fore.get("sources", [])]
    status += [f"| {t['id']} | teamuppgift | uppgivet | team |" for t in fore.get("team", [])]
    for e in efter.get("events", []):
        st = "öppen invändning" if e.get("kind") == "dispute" else "uppgivet"
        status.append(f"| {e['id']} | {KIND.get(e.get('kind'), e.get('kind'))} | {st} | {_refs(e.get('refs'))} |")
    status += [f"| K{n} | {c.get('title', '')} | hypotes, ej verifierad | {_refs(c.get('refs'))} |" for n, c in enumerate(kort, 1)]
    lines += _section("Status per post", status)

    rows = ["| scenario | allvarlighet | sannolikhet | beslut | ägare | skäl | omprövas |",
            "|---|---|---|---|---|---|---|"]
    rows += [f"| K{n} {c.get('title', '')} |  |  |  |  |  |  |" for n, c in enumerate(kort, 1)]
    rows += [
        "",
        "Tillåtna beslut: **åtgärda**, **acceptera medvetet**, **väntar**.",
        "",
        "Låg sannolikhet är inte skäl att acceptera. En irreversibel eller "
        "samhällspåverkande risk kräver ett skäl som namnger vilka som drabbas "
        "och om det går att återställa. Allvarlighet väger tyngre än sannolikhet.",
    ]
    lines += _section("Riskbeslut", rows)

    lines += _section(
        "Återprövning",
        [
            "Öppna granskningen igen när:",
            "",
            "- [ ] en invändning ska stängas (kräver en människa med skäl)",
            "- [ ] nya eller ändrade dokumentrader tillkommer",
            "- [ ] ett test har ett observerat utfall med bevarat underlag",
            "- [ ] en indikator är observerad (stödjer eller motbevisar scenariot)",
            "- [ ] förutsättningarna för piloten ändras (version, omfattning, grupp)",
            "",
            "Nästa omprövningsdatum: __________",
        ],
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("result", type=Path, help="JSON från workshop.py")
    parser.add_argument("-o", "--out", type=Path, help="Skriv till fil i stället för stdout")
    args = parser.parse_args()
    try:
        result = json.loads(args.result.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"kunde inte läsa {args.result}: {error}", file=sys.stderr)
        return 2
    brief = build(result)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(brief, encoding="utf-8")
        print(args.out)
    else:
        print(brief)
    return 0


if __name__ == "__main__":
    sys.exit(main())
