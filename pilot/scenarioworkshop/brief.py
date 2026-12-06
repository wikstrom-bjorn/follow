"""One page from a workshop run: decision, material, uncertainty, tests, owner.

Cards from the model are hypotheses. The brief may never mark them as tested
or decided – only an observed outcome with preserved material can become
"tested", and only a human can decide.

    python3 brief.py KORNING.json [-o brief.md]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import date
from pathlib import Path

from lang import lang, tr

KIND_SV = {
    "add": "tillägg (teamuppgift)",
    "correct": "rättelse (teamuppgift)",
    "dispute": "invändning (öppen)",
    "propose": "föreslagen mekanism",
}
KIND_EN = {
    "add": "addition (team claim)",
    "correct": "correction (team claim)",
    "dispute": "objection (open)",
    "propose": "proposed mechanism",
}


def t(sv: str, en: str) -> str:
    return tr(sv, en)


def kind(value):
    return (KIND_EN if lang() == "en" else KIND_SV).get(value, value)


def _refs(ids: list[str] | None) -> str:
    return ", ".join(ids or []) or "–"


def _section(title: str, rows: list[str]) -> list[str]:
    return [f"## {title}", ""] + rows + [""]


def build(result: dict) -> str:
    fore = result.get("karta_före") or {}
    efter = result.get("karta_efter") or {}
    kort = result.get("kort_efter") or []
    frågor = result.get("frågor") or []
    modell = result.get("modell") or t("manuell", "manual")

    lines = [
        f"# {t('Granskningsbrief', 'Review brief')} – {fore.get('version', t('okänd version', 'unknown version'))}",
        "",
        f"**{t('Fall', 'Case')}:** {fore.get('case', '')}",
        f"**{t('Datum', 'Date')}:** {date.today().isoformat()} · "
        f"**{t('Modell', 'Model')}:** {modell} · "
        f"**{t('Generator', 'Generator')}:** {result.get('generator', '')}",
        "",
        t("> Status i denna brief: dokumentrader är observerat material, teamets "
          "påståenden är uppgivna, scenarier är hypoteser. Inget här är testat "
          "eller beslutat.",
          "> Status in this brief: document lines are observed material, the team's "
          "claims are stated, scenarios are hypotheses. Nothing here is tested or "
          "decided."),
        t("> Maskinkontrollerat: format, källor och tal. Om ett test är meningsfullt "
          "eller motsägelsefritt avgörs av en människa.",
          "> Machine-checked: format, sources and numbers. Whether a test is "
          "meaningful or self-contradictory is for a human to judge."),
        "",
    ]

    lines += _section(
        t("Beslut som briefen underbygger", "Decision this brief supports"),
        [f"{fore.get('case', '')} {t('Ansvarig beslutsägare', 'Accountable decision owner')}: ______________________"],
    )

    ändringar = [
        f"- **{e['id']}** – {kind(e.get('kind'))}: {e.get('text', '')}"
        + (f" _(motivering: {e['reason']})_" if e.get("reason") else "")
        for e in efter.get("events", [])
    ] or [t("- Inga ändringar.", "- No changes.")]
    lines += _section(
        t("Underlag", "Material"),
        [t("### Dokumentrader (låsta)", "### Document lines (locked)"), ""]
        + [f"- **{s['id']}** – {s['text']}" for s in fore.get("sources", [])]
        + ["", t("### Teamuppgifter", "### Team claims"), ""]
        + [f"- **{t_['id']}** – {t_['text']}" for t_ in fore.get("team", [])]
        + ["", t("### Ändringar under workshopen", "### Changes during the workshop"), ""]
        + ändringar,
    )

    scen = []
    for n, c in enumerate(kort, 1):
        scen += [
            f"### {n}. {c.get('title', '')}",
            "",
            t("- **HYPOTES, ej verifierad**", "- **HYPOTHESIS, not verified**"),
            f"- {t('Antagande', 'Assumption')}: {c.get('assumption', '')}",
            f"- {t('Möjlig effekt', 'Possible effect')}: {c.get('effect', '')}",
            f"- {t('Möjlig nytta', 'Possible benefit')}: {c.get('benefit', '')}",
            f"- {t('Test', 'Test')}: {c.get('test', '')}",
            f"- {t('Beslutströskel', 'Decision threshold')}: {c.get('decision', '')}",
            f"- {t('Paradox (mått som förbättras medan skadan ökar)', 'Paradox (a measure that improves while harm grows)')}: {c.get('paradox', '')}",
            f"- {t('Kostnadsbärare', 'Cost bearer')}: {c.get('kostnadsbarare', '')}",
            f"- {t('Bisociation', 'Bisociation')}: {c.get('bikosiation', '')}",
            f"- {t('Mekanism', 'Mechanism')}: {c.get('mekanism', '')}",
            f"- {t('Tid', 'Time')}: {t('nära', 'near')} – {c.get('tid_nara', '')}; "
            f"{t('långt', 'long')} – {c.get('tid_lang', '')}",
            f"- {t('Berörda', 'Affected')}: {t('direkt', 'direct')} – {c.get('direkt', '')}; "
            f"{t('indirekt', 'indirect')} – {c.get('indirekt', '')}; "
            f"{t('tredje part', 'third party')} – {c.get('tredje_part', '')}; "
            f"{t('samhälle', 'society')} – {c.get('samhalle', '')}",
            f"- {t('Indikator', 'Indicator')}: {c.get('indikator', '')}",
            f"- {t('Motbevis', 'Counter-evidence')}: {c.get('motbevis', '')}",
            f"- {t('Konfidens', 'Confidence')}: {c.get('konfidens', '')} · "
            f"{t('Reversibel', 'Reversible')}: {c.get('reversibel', '')}",
            f"- {t('Referenser', 'References')}: {_refs(c.get('refs'))}"
            + (f" · {t('teamrapport', 'team report')}: {c['team_link']}" if c.get("team_link") else ""),
            "",
        ]
    lines += _section(t("Scenarier", "Scenarios"),
                      scen or [t("Inga scenarier.", "No scenarios.")])

    obd = result.get("obduktion") or []
    obd_rows = []
    for n, o in enumerate(obd, 1):
        obd_rows += [
            f"### {n}. {t('Antagen orsakskedja', 'Assumed causal chain')}",
            "",
            f"- {t('Orsak', 'Cause')}: {o.get('orsak', '')}",
            f"- {t('Drabbade', 'Affected')}: {o.get('drabbad', '')}",
            f"- {t('Tidig signal', 'Early signal')}: {o.get('tidig_signal', '')}",
            f"- {t('Test som hade fångat det', 'Test that would have caught it')}: {o.get('test', '')}",
            "",
        ]
    lines += _section(
        t("Obduktion (pre-mortem) – antaget misslyckande",
          "Post-mortem (pre-mortem) – assumed failure"),
        obd_rows or [t("Ingen obduktion i denna körning.", "No post-mortem in this run.")])

    lines += _section(
        t("Viktigaste osäkerhet", "Most important uncertainty"),
        [f"- {q.get('topic', '')}: {q.get('question', '')}" for q in frågor]
        or [t("- Inga följdfrågor genererades.", "- No follow-up questions were generated.")],
    )

    lines += _section(
        t("Föreslagna tester", "Proposed tests"),
        [f"- {c.get('test', '')}" for c in kort if c.get("test")] or ["–"],
    )

    lines += _section(
        t("Indikatorer att följa upp", "Indicators to follow up"),
        [f"- K{n} {c.get('title', '')}: {c.get('indikator', '')} "
         f"({t('motbevis', 'counter-evidence')}: {c.get('motbevis', '')})"
         for n, c in enumerate(kort, 1) if c.get("indikator")] or ["–"],
    )

    status = [f"| id | {t('post', 'item')} | {t('status', 'status')} | {t('underlag', 'material')} |",
              "|---|---|---|---|"]
    status += [f"| {s['id']} | {t('dokumentrad', 'document line')} | "
               f"{t('observerat', 'observed')} | {t('källa', 'source')} |"
               for s in fore.get("sources", [])]
    status += [f"| {t_['id']} | {t('teamuppgift', 'team claim')} | "
               f"{t('uppgivet', 'stated')} | team |"
               for t_ in fore.get("team", [])]
    for e in efter.get("events", []):
        st = (t("öppen invändning", "open objection")
              if e.get("kind") == "dispute" else t("uppgivet", "stated"))
        status.append(f"| {e['id']} | {kind(e.get('kind'))} | {st} | {_refs(e.get('refs'))} |")
    status += [f"| K{n} | {c.get('title', '')} | "
               f"{t('hypotes, ej verifierad', 'hypothesis, not verified')} | "
               f"{_refs(c.get('refs'))} |" for n, c in enumerate(kort, 1)]
    lines += _section(t("Status per post", "Status per item"), status)

    rows = [f"| {t('scenario', 'scenario')} | {t('allvarlighet', 'severity')} | "
            f"{t('sannolikhet', 'likelihood')} | {t('beslut', 'decision')} | "
            f"{t('ägare', 'owner')} | {t('skäl', 'reason')} | "
            f"{t('omprövas', 'revisited')} |",
            "|---|---|---|---|---|---|---|"]
    rows += [f"| K{n} {c.get('title', '')} |  |  |  |  |  |  |"
             for n, c in enumerate(kort, 1)]
    rows += [
        "",
        t("Tillåtna beslut: **åtgärda**, **acceptera medvetet**, **väntar**.",
          "Allowed decisions: **fix**, **accept knowingly**, **wait**."),
        "",
        t("Låg sannolikhet är inte skäl att acceptera. En irreversibel eller "
          "samhällspåverkande risk kräver ett skäl som namnger vilka som drabbas "
          "och om det går att återställa. Allvarlighet väger tyngre än sannolikhet.",
          "Low likelihood is not a reason to accept. An irreversible or "
          "society-affecting risk needs a reason that names who is affected and "
          "whether it can be undone. Severity weighs heavier than likelihood."),
    ]
    lines += _section(t("Riskbeslut", "Risk decisions"), rows)

    lines += _section(
        t("Återprövning", "Re-review"),
        [
            t("Öppna granskningen igen när:", "Open the review again when:"),
            "",
            t("- [ ] en invändning ska stängas (kräver en människa med skäl)",
              "- [ ] an objection is to be closed (requires a human with a reason)"),
            t("- [ ] nya eller ändrade dokumentrader tillkommer",
              "- [ ] new or changed document lines appear"),
            t("- [ ] ett test har ett observerat utfall med bevarat underlag",
              "- [ ] a test has an observed outcome with preserved material"),
            t("- [ ] en indikator är observerad (stödjer eller motbevisar scenariot)",
              "- [ ] an indicator is observed (supports or refutes the scenario)"),
            t("- [ ] förutsättningarna för piloten ändras (version, omfattning, grupp)",
              "- [ ] the pilot's conditions change (version, scope, group)"),
            "",
            t("Nästa omprövningsdatum: __________", "Next review date: __________"),
        ],
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("result", type=Path, help="JSON från workshop.py")
    parser.add_argument("-o", "--out", type=Path, help="Skriv till fil i stället för stdout")
    parser.add_argument("--lang", choices=("sv", "en"), help="Språk (annars FOLLOW_LANG)")
    args = parser.parse_args()
    if args.lang:
        os.environ["FOLLOW_LANG"] = args.lang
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
