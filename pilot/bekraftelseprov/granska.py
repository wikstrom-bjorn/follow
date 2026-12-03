"""Lokalt test av granskningsspärren, inte en behörighets- eller sanningskontroll."""
import argparse
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
FIELDS = ("beslut", "villkor", "ansvar", "öppet")


def load_cases():
    original = json.loads((HERE / "../../data/fall.json").read_text())["fall"]
    cases = {c["id"]: c["möte"] for c in original}
    cases.update({c["id"]: c["meeting"] for c in json.loads((HERE / "NYA_FALL.json").read_text())})
    return {i: re.split(r" (?=[A-Z]: )", m) for i, m in cases.items()}


def load_drafts():
    paths = (HERE / "../forsta-prov/RAVAR.jsonl", HERE / "NYA_RAVAR.jsonl")
    rows = (json.loads(line) for p in paths for line in p.read_text().splitlines())
    return {r["fall"]: r["text"] for r in rows if r["metod"] == "follow_kallstod"}


def export(entry, source):
    if not isinstance(entry, dict) or not isinstance(entry.get("granskare"), str) or not entry["granskare"].strip():
        raise ValueError("Granskare saknas.")
    if not isinstance(entry.get("fält"), dict) or set(entry["fält"]) != set(FIELDS):
        raise ValueError("Alla fyra fält måste granskas separat.")
    lines = ["ENDAST SYNTETISKT TEST", "Granskare: " + entry["granskare"]]
    for key in FIELDS:
        field = entry["fält"][key]
        if not isinstance(field, dict):
            raise ValueError(f"{key}: ogiltigt fält.")
        status, value, refs = (field.get(k) for k in ("status", "text", "rader"))
        if status == "ej_angivet" and value == "" and refs == "hela_utdraget" and key != "beslut":
            lines.append(f"{key.upper()}: Ej angivet efter kontroll av hela utdraget.")
            continue
        if status != "styrkt" or not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key}: inte bekräftat eller styrkt text saknas.")
        whole = refs == "hela_utdraget" and key in ("ansvar", "öppet")
        if not whole and not (isinstance(refs, list) and refs and all(type(n) is int and 1 <= n <= len(source) for n in refs)):
            raise ValueError(f"{key}: ange giltiga källrader.")
        citations = source if whole else [source[n - 1] for n in refs]
        lines.append(f"{key.upper()}: {value}\n  Källa: " + " | ".join(citations))
    return "\n".join(lines)


def main():
    cases = load_cases()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("case", choices=cases)
    p.add_argument("--granskning", type=Path, help="Läs en granskning i JSON och pröva exportspärren.")
    p.add_argument("--mall", action="store_true", help="Skriv en tom granskningsmall i JSON.")
    a = p.parse_args()
    if a.mall:
        print(json.dumps({"granskare":"", "fält":{k:{"status":"väntar","text":"","rader":[]} for k in FIELDS}}, ensure_ascii=False, indent=2))
    elif a.granskning:
        try:
            print(export(json.loads(a.granskning.read_text()), cases[a.case]))
        except (ValueError, OSError) as exc:
            print(f"BLOCKERAD: {exc}", file=sys.stderr)
            return 2
    else:
        source = "\n".join(f"{n}. {r}" for n, r in enumerate(cases[a.case], 1))
        print(f"KÄLLA\n{source}\n\nOBEKRÄFTAT UTKAST\n{load_drafts()[a.case]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
