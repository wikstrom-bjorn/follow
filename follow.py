#!/usr/bin/env python3
"""follow – pushback för projekt som inför AI eller digitaliserar.

    follow intake [--out intake.md] [--interactive]
    follow review intake.md [--provider ollama|subq] [--model M] [--out brief.md]

Intake samlar svar med status: DOK (dokumenterat), TEAM (teamets uppgift)
eller OKÄNT. Review bygger en karta av dem, genererar scenarier och skriver
en beslutssida. Scenarier är alltid hypoteser.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from contextlib import contextmanager
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "pilot/scenarioworkshop"))

import brief as brief_mod  # noqa: E402
import workshop  # noqa: E402

TEMPLATE = HERE / "pilot/scenarioworkshop/INTAKE.md"
STATUS = {"dok": "DOK", "d": "DOK", "dokumenterat": "DOK",
          "team": "TEAM", "t": "TEAM", "uppgift": "TEAM",
          "okant": "OKÄNT", "okänt": "OKÄNT", "k": "OKÄNT", "?": "OKÄNT",
          "documented": "DOK", "claim": "TEAM", "unknown": "OKÄNT"}


def lang() -> str:
    """FOLLOW_LANG=sv|en. Statuskoderna DOK/TEAM/OKÄNT är fasta i båda."""
    value = os.environ.get("FOLLOW_LANG", "sv").strip().lower()
    return "en" if value.startswith("en") else "sv"


def template_path() -> Path:
    return TEMPLATE.with_name("INTAKE.en.md") if lang() == "en" else TEMPLATE


def questions() -> list[tuple[str, str]]:
    """(sektion, fråga) från INTAKE.md – frågorna bor i dokumentet, inte i koden."""
    rows, section = [], ""
    for line in template_path().read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        elif line.startswith("- ") and "?" in line:
            rows.append((section, line[2:].strip()))
    return rows


def template(name: str) -> str:
    lines = [f"# Intake – {name}", "",
             "Fyll i `svar` och `status` per fråga. Status: DOK, TEAM eller OKÄNT.",
             "Tomt svar räknas alltid som OKÄNT.", ""]
    for section, question in questions():
        lines += [f"## {section}", "", f"### {question}", "- svar:", "- status: OKÄNT", ""]
    return "\n".join(lines)


def render(entries: list[dict], name: str) -> str:
    lines = [f"# Intake – {name}", "",
             "Fyll i `svar` och `status` per fråga. Status: DOK, TEAM eller OKÄNT.",
             "Tomt svar räknas alltid som OKÄNT.", ""]
    for entry in entries:
        lines += [f"## {entry['section']}", "", f"### {entry['question']}",
                  f"- svar: {entry['answer']}", f"- status: {entry['status']}"]
        if entry.get("kalla"):
            lines.append(f"- källa: {entry['kalla']}")
        lines.append("")
    return "\n".join(lines)


STOP = set("""vad vilka vilken vilket vem hur när var finns gör går kan ska bör
är som och eller för med utan den det att till från över under själv detta
dessa något någon
what which who how when where does is are the and or for with without from
into about this that these those you your they their""".split())
TEAM_RE = re.compile(
    r"\b(vi|we)\s+(tror|vill|planerar|antar|hoppas|uppger|believe|plan|assume|hope|think)\b"
    r"|\b(hypotes|hypothesis|vi uppger|we assume)\b",
    re.IGNORECASE,
)


def keywords(question: str) -> list[str]:
    words = re.findall(r"[0-9a-zA-ZåäöÅÄÖ]+", question.lower())
    return [w for w in words if len(w) >= 4 and w not in STOP]


SUFFIX = ("ningen", "ningar", "ande", "arna", "erna", "orna", "ing", "ar", "er",
          "or", "en", "et", "an", "na", "s")


def stem(word: str) -> str:
    for suffix in SUFFIX:
        if len(word) > len(suffix) + 3 and word.endswith(suffix):
            return word[: -len(suffix)]
    return word


def tokens(text: str) -> set[str]:
    return {stem(w) for w in re.findall(r"[a-zåäö0-9]+", text.lower())}


def hits(word: str, toks: set[str]) -> bool:
    return stem(word) in toks


def git_files(folder: Path):
    """Filer som git spårar i mappen, om den är ett repo – annars None."""
    try:
        proc = subprocess.run(
            ["git", "-C", str(folder), "ls-files", "-z"],
            capture_output=True, text=True, check=False,
        )
    except OSError:
        return None
    if proc.returncode != 0:
        return None
    return [folder / name for name in proc.stdout.split("\0") if name]


def git_version(folder: Path) -> str:
    """Kort commit + om arbetsträdet är ändrat, för spårbarhet i liggaren."""
    try:
        head = subprocess.run(["git", "-C", str(folder), "rev-parse", "--short", "HEAD"],
                              capture_output=True, text=True, check=False)
        dirty = subprocess.run(["git", "-C", str(folder), "status", "--porcelain"],
                               capture_output=True, text=True, check=False)
    except OSError:
        return "–"
    if head.returncode != 0:
        return "ingen commit"
    return head.stdout.strip() + (" (ändrad)" if dirty.stdout.strip() else "")


def in_workdir(folder: Path, path: Path) -> bool:
    """Follows egen arbetsmapp (intake, reviews, underlag) är inte projektunderlag."""
    try:
        path.relative_to(Path(folder) / "follow")
    except ValueError:
        return False
    return True


def paragraphs(folder: Path, max_files: int = 300):
    skip = {".git", "node_modules", "_tools", "output", ".venv", "__pycache__"}
    tracked = git_files(folder)
    seen = 0
    for path in tracked if tracked is not None else sorted(folder.rglob("*")):
        if seen >= max_files:
            return
        if not path.is_file() or path.suffix.lower() not in {".md", ".txt"}:
            continue
        if in_workdir(folder, path):
            continue
        parts = path.relative_to(folder).parts
        if any(part in skip or part.lower().startswith(("arkiv", "archive", "backup")) for part in parts):
            continue
        seen += 1
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        heading = ""
        for block in re.split(r"\n\s*\n", text):
            block = " ".join(block.split())
            if block.startswith("#"):
                heading = block.lstrip("# ").strip()
                continue
            if 40 <= len(block) <= 700:
                yield path, heading, block


def survey(folder: Path, name: str) -> list[dict]:
    """Heuristiskt utkast: matcha frågor mot stycken, källmärk varje svar.

    Precision före täckning: en påhittad DOK-rad är värre än en tom.
    Kräver minst två träffar och att hälften av frågans nyckelord matchar
    (efter enkel stamning, med rubriken som kontext).
    """
    entries = parse_intake(template(name))
    pool = [(path, heading, block, len(path.relative_to(folder).parts), tokens(f"{heading} {block}"))
            for path, heading, block in paragraphs(folder)]
    filled = 0
    for entry in entries:
        if filled >= 15:
            break
        words = keywords(entry["question"])
        if not words:
            continue
        ranked = []
        for path, heading, block, depth, toks in pool:
            found = sum(1 for word in words if hits(word, toks))
            if found >= 2:
                ranked.append((found + (1 if depth <= 2 else 0), found, path, block))
        ranked.sort(key=lambda row: (-row[0], len(row[3])))
        if not ranked or ranked[0][1] / len(words) < 0.5:
            continue
        _, found, path, block = ranked[0]
        entry["answer"] = block[:400]
        entry["status"] = "TEAM" if TEAM_RE.search(block) else "DOK"
        entry["kalla"] = f"{path.relative_to(folder)} (matchning {found}/{len(words)})"
        filled += 1
    return entries


TEXT_SUFFIXES = {".md", ".txt", ".py", ".ts", ".tsx", ".js", ".jsx", ".json", ".toml",
                 ".yaml", ".yml", ".sql", ".sh", ".css", ".html", ".rs", ".go", ".java",
                 ".c", ".h", ".cpp", ".csv"}
SKIP_PARTS = {".git", "node_modules", "_tools", "output", ".venv", "__pycache__",
              "dist", "build"}


def project_text(folder: Path, max_chars: int, max_files: int = 300,
                 per_file: int = 4_000) -> str:
    """Git-spårade textfiler som en enda prompt, med tak per fil och totalt.

    README först, sedan dokumentation, sedan resten – annars kan en stor
    CHANGELOG äta hela budgeten innan projektet har beskrivit sig själv.
    """
    tracked = git_files(folder)
    paths = tracked if tracked is not None else sorted(folder.rglob("*"))

    def priority(path: Path) -> int:
        rel = str(path.relative_to(folder)).lower()
        if Path(rel).name.startswith("readme"):
            return 0
        return 1 if rel.startswith("docs/") or rel.endswith(".md") else 2

    blocks, total = [], 0
    for path in sorted(paths, key=priority):
        if len(blocks) >= max_files or total >= max_chars:
            break
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if in_workdir(folder, path):
            continue
        parts = path.relative_to(folder).parts
        if any(part in SKIP_PARTS or part.lower().startswith(("arkiv", "archive", "backup"))
               for part in parts):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")[:per_file]
        except OSError:
            continue
        text = text[: max_chars - total]
        if not text:
            break
        blocks.append(f"### FIL: {path.relative_to(folder)}\n{text}")
        total += len(text)
    return "\n\n".join(blocks)


SURVEY_SCHEMA = {
    "type": "object",
    "properties": {"answers": {"type": "array", "maxItems": 15, "items": {
        "type": "object",
        "properties": {
            "question": {"type": "string"},
            "answer": {"type": "string"},
            "status": {"type": "string", "enum": ["DOK", "TEAM", "OKÄNT"]},
            "kalla": {"anyOf": [{"type": "string"}, {"type": "null"}]},
        },
        "required": ["question", "answer", "status", "kalla"],
        "additionalProperties": False,
    }}},
    "required": ["answers"],
    "additionalProperties": False,
}

SURVEY_RULE = """Du läser ett projekt för att fylla i en intake inför en konsekvensgranskning.
Besvara frågorna enbart med stöd i filerna nedan.

Status per svar:
- DOK: påståendet står dokumenterat i en fil. kalla = filens relativa sökväg.
- TEAM: teamets tro, plan eller påstående utan underlag. kalla = sökvägen om det står i en fil, annars null.
- OKÄNT: inget i filerna svarar. answer = "" och kalla = null.

Regler: hitta inte på. Korta svar (högst 400 tecken). Använd frågans exakta text.
Fyll högst 15 frågor; resten lämnas OKÄNT. Svara med JSON enligt schemat."""

NUMBER = re.compile(r"\d+(?:[.,]\d+)?")


def grounded(answer: str, source: str) -> bool:
    """Varje tal i svaret måste gå att hitta i den citerade filen."""
    for number in NUMBER.findall(answer):
        forms = {number, number.replace(",", "."), number.replace(".", ",")}
        if not any(form in source for form in forms):
            return False
    return True


def checked_survey(data: dict, folder: Path, entries: list[dict]) -> list[dict]:
    """Behåll bara svar som pekar på en verklig fil och inte hittar på tal."""
    folder = folder.resolve()
    by_question = {entry["question"]: entry for entry in entries}
    filled = 0
    for row in data.get("answers") or []:
        if filled >= 15 or not isinstance(row, dict):
            break
        entry = by_question.get((row.get("question") or "").strip())
        if entry is None or entry["status"] != "OKÄNT":
            continue
        status = row.get("status")
        answer = (row.get("answer") or "").strip()
        kalla = (row.get("kalla") or "").strip() or None
        if status not in {"DOK", "TEAM"} or not answer or len(answer) > 600:
            continue
        source = ""
        if kalla:
            path = (folder / kalla).resolve()
            if not path.is_file() or folder not in path.parents:
                continue
            source = path.read_text(encoding="utf-8", errors="replace")
        if status == "DOK" and not kalla:
            continue
        if source and not grounded(answer, source):
            continue
        entry["answer"] = answer[:400]
        entry["status"] = status
        if kalla:
            entry["kalla"] = f"{kalla} (AI-utkast, ej granskat)"
        filled += 1
    return entries


def resolve_provider(provider: str | None) -> str | None:
    """'auto' = SubQ om SUBQ_API_KEY finns, annars Ollama. Okänt läge avvisas."""
    if provider in (None, ""):
        return None
    if provider == "auto":
        return "subq" if os.environ.get("SUBQ_API_KEY") else "ollama"
    if provider not in ("ollama", "subq"):
        raise ValueError(f"okänd leverantör: {provider} (välj auto, ollama eller subq)")
    return provider


@contextmanager
def provider_scope(provider: str | None = None, model: str | None = None):
    """Sätt modellval under ett anrop och återställ sedan (MCP-servern lever kvar)."""
    provider = resolve_provider(provider)
    previous = (workshop.PROVIDER, workshop.MODEL, workshop.SUBQ_MODEL)
    if provider:
        workshop.PROVIDER = provider
    if model:
        workshop.MODEL = model
        workshop.SUBQ_MODEL = model
    try:
        yield workshop.PROVIDER
    finally:
        workshop.PROVIDER, workshop.MODEL, workshop.SUBQ_MODEL = previous


def survey_ai(folder: Path, name: str, provider: str | None = None,
              model: str | None = None) -> list[dict]:
    """Modellassisterat utkast: läs hela mappen och fyll intake med källa och status.

    Allt som modellen fyller i är ett utkast. En människa granskar före review.
    """
    folder = folder.expanduser().resolve()
    entries = parse_intake(template(name))
    with provider_scope(provider, model):
        # Savant klarar 4M; en lokal Ollama-modell kör med FOLLOW_NUM_CTX (8k som standard).
        limit = 400_000 if workshop.PROVIDER == "subq" else 12_000
        files = project_text(folder, limit)
        if not files:
            raise ValueError(f"inga läsbara textfiler i {folder}")
        prompt = (SURVEY_RULE
                  + "\n\nFRÅGOR:\n" + "\n".join(f"- {q}" for _, q in questions())
                  + "\n\nFILER:\n" + files)
        data = workshop.call(prompt, SURVEY_SCHEMA)
    return checked_survey(data, folder, entries)


UNDERLAG = Path("follow/underlag")
MANIFEST = "manifest.jsonl"
TYPES = ("dok", "team", "extern")


def ingest(paths, typ: str, kalla: str, out_dir: Path = UNDERLAG,
           bekrafta: bool = False, max_bytes: int = 5_000_000) -> tuple[list[dict], list]:
    """Kopiera textfiler in i underlaget och bokför proveniens i manifestet.

    Innehållet lagras en gång per hash. En post är en *föreslagen*
    klassificering (dok/team/extern) tills en människa bekräftar den.
    Returnerar (nya rader, överhoppade filer).
    """
    if typ not in TYPES:
        raise ValueError(f"okänd typ: {typ} (välj {', '.join(TYPES)})")
    if not kalla.strip():
        raise ValueError("källa krävs: URL, commit eller annan proveniens")
    out = Path(out_dir)
    manifest = out / MANIFEST
    known = set()
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            if line.strip():
                row = json.loads(line)
                known.add((row["sha256"], row["typ"], row["kalla"]))
    files = []
    for item in paths:
        path = Path(item).expanduser()
        if path.is_dir():
            files += sorted(p for p in path.rglob("*")
                            if p.is_file()
                            and not any(part in SKIP_PARTS or part.startswith(".")
                                        for part in p.relative_to(path).parts))
        elif path.is_file():
            files.append(path)
        else:
            raise FileNotFoundError(f"{path} finns inte")
    rows, skipped = [], []
    for path in files:
        data = path.read_bytes()
        if len(data) > max_bytes:
            skipped.append((str(path), "för stor"))
            continue
        if b"\0" in data[:4096]:
            skipped.append((str(path), "binär"))
            continue
        digest = hashlib.sha256(data).hexdigest()
        if (digest, typ, kalla) in known:
            continue
        stored = out / digest[:16] / path.name
        stored.parent.mkdir(parents=True, exist_ok=True)
        if not stored.exists():
            stored.write_bytes(data)
        rows.append({"fil": str(stored.relative_to(out)), "original": str(path.resolve()),
                     "typ": typ, "kalla": kalla, "bekraftad": bekrafta,
                     "sha256": digest, "bytes": len(data),
                     "tagen": date.today().isoformat()})
        known.add((digest, typ, kalla))
    if rows:
        manifest.parent.mkdir(parents=True, exist_ok=True)
        with manifest.open("a", encoding="utf-8") as handle:
            for row in rows:
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return rows, skipped


def manifest_entries(folder: Path, max_chars: int = 2000,
                     max_items: int = 50) -> list[dict]:
    """D/T-poster från underlagsmanifestet, med källan bevarad.

    Endast dok och team tas in. Externa källor (villkor, regler) får inte bli
    dokumentrader – de hör i ett eget lager och kopplas in senare.
    """
    folder = Path(folder)
    path = folder / "follow" / "underlag" / MANIFEST
    if not path.exists():
        return []
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if len(entries) >= max_items:
            break
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("typ") not in ("dok", "team"):
            continue
        try:
            text = (folder / "follow" / "underlag" / row.get("fil", "")).read_text(
                encoding="utf-8", errors="replace")
        except OSError:
            continue
        body = " ".join(text.split())
        if len(body) > max_chars:
            body = body[:max_chars].rstrip() + " …"
        entries.append({"section": "Underlag",
                        "question": f"Innehåll i {row['fil']}",
                        "answer": body,
                        "status": "DOK" if row["typ"] == "dok" else "TEAM",
                        "kalla": row.get("kalla", "")})
    return entries


def parse_intake(text: str) -> list[dict]:
    entries, section = [], ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        elif line.startswith("### "):
            entries.append({"section": section, "question": line[4:].strip(),
                            "answer": "", "status": "OKÄNT"})
        elif entries and line.strip().lower().startswith("- svar:"):
            entries[-1]["answer"] = line.split(":", 1)[1].strip()
        elif entries and line.strip().lower().startswith("- status:"):
            value = line.split(":", 1)[1].strip().lower()
            entries[-1]["status"] = STATUS.get(value, "OKÄNT")
        elif entries and line.strip().lower().startswith("- källa:"):
            entries[-1]["kalla"] = line.split(":", 1)[1].strip()
    for entry in entries:
        if not entry["answer"].strip():
            entry["status"] = "OKÄNT"
    return entries


def build_state(entries: list[dict], name: str) -> tuple[dict, list[str]]:
    sources, team, unknown = [], [], []
    for entry in entries:
        source = f" (källa: {entry['kalla']})" if entry.get("kalla") else ""
        text = f"{entry['section']}: {entry['question']} Svar: {entry['answer']}{source}"
        if entry["status"] == "DOK":
            sources.append({"id": f"D{len(sources) + 1}", "text": text})
        elif entry["status"] == "TEAM":
            team.append({"id": f"T{len(team) + 1}", "text": text})
        else:
            unknown.append(f"{entry['section']}: {entry['question']}")
    state = {"version": date.today().isoformat(), "case": name,
             "sources": sources, "team": team, "events": []}
    return state, unknown


def ask(out: Path, name: str) -> None:
    """Fråga per fråga i terminalen och spara efter varje svar (Ctrl-D avbryter)."""
    entries = [{"section": section, "question": question,
                "answer": "", "status": "OKÄNT"}
               for section, question in questions()]
    print("Svara per fråga. Tomt svar räknas som OKÄNT. Ctrl-D avbryter och behåller svaren.",
          file=sys.stderr)
    for entry in entries:
        print(f"\n## {entry['section']}\n{entry['question']}", file=sys.stderr)
        try:
            entry["answer"] = input("svar: ").strip()
            if entry["answer"]:
                while True:
                    raw = input("status [DOK/TEAM/OKÄNT] (Enter = OKÄNT): ").strip().lower()
                    if not raw:
                        break
                    if raw in STATUS:
                        entry["status"] = STATUS[raw]
                        break
                    print("Ange DOK, TEAM eller OKÄNT.", file=sys.stderr)
        except EOFError:
            out.write_text(render(entries, name), encoding="utf-8")
            break
        out.write_text(render(entries, name), encoding="utf-8")


def free_path(path: Path) -> Path:
    """Första lediga namn: brief.md, brief-02.md, brief-03.md …"""
    if not path.exists():
        return path
    n = 2
    while True:
        candidate = path.with_name(f"{path.stem}-{n:02d}{path.suffix}")
        if not candidate.exists():
            return candidate
        n += 1


def cmd_intake(args) -> int:
    if args.interactive and args.source:
        print("--interactive och --from kan inte kombineras.", file=sys.stderr)
        return 2
    if args.ai and not args.source:
        print("--ai kräver --from MAPP.", file=sys.stderr)
        return 2
    out = Path(args.out)
    if out.exists():
        print(f"{out} finns redan – fyll i den i stället för att skriva över.", file=sys.stderr)
        return 2
    if args.source:
        folder = Path(args.source).expanduser()
        if not folder.is_dir():
            print(f"{folder} är ingen mapp", file=sys.stderr)
            return 2
        try:
            entries = (survey_ai(folder, args.name, args.provider, args.model)
                       if args.ai else survey(folder, args.name))
        except (ValueError, OSError) as error:
            print(f"utkastet misslyckades: {error}", file=sys.stderr)
            return 1
        entries += manifest_entries(folder)
        out.write_text(render(entries, args.name), encoding="utf-8")
        filled = sum(1 for e in entries if e["status"] != "OKÄNT")
        print(f"{out}  ({filled}/{len(entries)} ifyllda som utkast – granska före review)",
              file=sys.stderr)
        print(out)
        return 0
    if args.interactive:
        ask(out, args.name)
        print(out)
        return 0
    out.write_text(template(args.name), encoding="utf-8")
    print(out)
    return 0


def run_review(intake_path: Path, provider: str | None, model: str | None):
    """Kör en granskning. Returnerar (brief_text, sammanfattning) eller (None, fel)."""
    try:
        text = intake_path.read_text(encoding="utf-8")
    except OSError as error:
        return None, f"kunde inte läsa {intake_path}: {error}"
    entries = parse_intake(text)
    header = next((line for line in text.splitlines() if line.startswith("# Intake")), "")
    name = header.split("–", 1)[1].strip() if "–" in header else intake_path.stem
    state, unknown = build_state(entries, name)
    if not state["sources"] and not state["team"]:
        return None, "Inga DOK- eller TEAM-svar – fyll i intake först."
    summary = (f"{len(state['sources'])} dokumenterade, {len(state['team'])} teamuppgifter, "
               f"{len(unknown)} okända")
    # MCP-servern lever hela sessionen: modellvalet gäller bara anropet och
    # anropsloggen nollställs så att en granskning inte smittar nästa.
    try:
        with provider_scope(provider, model) as provider_used:
            workshop.raw.clear()
            model_used = workshop.SUBQ_MODEL if provider_used == "subq" else workshop.MODEL
            frågor = workshop.questions(state)
            kort = workshop.cards(state)
            obduktion = workshop.premortem(state)
    except ValueError as error:
        return None, str(error)
    except OSError as error:
        return None, f"kunde inte nå modellen: {error}"
    result = {
        "modell": model_used,
        "generator": provider_used,
        "frågor": frågor + [{"topic": "okänt från intake", "question": q} for q in unknown],
        "karta_före": state, "karta_efter": state,
        "kort_före": kort, "kort_efter": kort,
        "obduktion": obduktion,
        "råa_anrop": list(workshop.raw),
    }
    return brief_mod.build(result), f"{summary} → {len(kort)} scenarier, {len(obduktion)} obduktioner"


def cmd_review(args) -> int:
    if args.out:
        out = Path(args.out)
        if out.exists():
            print(f"{out} finns redan – välj ett annat namn.", file=sys.stderr)
            return 2
    else:
        out = free_path(Path(f"brief-{date.today().isoformat()}.md"))
    brief_text, summary = run_review(Path(args.intake), args.provider, args.model)
    print(f"# {summary}", file=sys.stderr)
    if brief_text is None:
        return 1
    out.write_text(brief_text, encoding="utf-8")
    print(out)
    return 0


LEDGER_HEADER = (
    "# Liggare\n\nVarje granskning är en rad. Beslut och status per scenario "
    "fylls i briefen, inte här.\n\n"
    "| datum | version | brief | underlag | scenarier | status |\n|---|---|---|---|---|---|\n"
)


def track(project, provider: str | None = None, model: str | None = None):
    """Följ en mapp över tid: intake, reviews/ och ledger.md.

    Returnerar (brief, meddelande, kod): 0 = granskning klar, 2 = intake
    skapad (granska och kör igen), 1 = avbruten. CLI och MCP delar denna.
    """
    project = Path(project).expanduser().resolve()
    follow_dir = project / "follow"
    reviews = follow_dir / "reviews"
    reviews.mkdir(parents=True, exist_ok=True)
    intake = follow_dir / "intake.md"
    ledger = follow_dir / "ledger.md"
    if not (project / ".git").exists():
        subprocess.run(["git", "-C", str(project), "init", "-q"], check=False)
        print(f"# git init: {project}", file=sys.stderr)
    version = git_version(project)
    if not intake.exists():
        entries = survey(project, project.name) + manifest_entries(project)
        intake.write_text(render(entries, project.name), encoding="utf-8")
        filled = sum(1 for e in entries if e["status"] != "OKÄNT")
        return None, (f"skapade {intake} ({filled} ifyllda som utkast från git-spårade filer) "
                      "– granska och kör igen."), 2
    if not ledger.exists():
        ledger.write_text(LEDGER_HEADER, encoding="utf-8")
    brief_text, summary = run_review(intake, provider, model)
    if brief_text is None:
        return None, f"avbruten: {summary}", 1
    today = date.today().isoformat()
    n = len(list(reviews.glob(f"{today}-*.md"))) + 1
    out = reviews / f"{today}-{n:02d}.md"
    out.write_text(brief_text, encoding="utf-8")
    scenarios = sum(brief_text.count(marker) for marker in
                    ("- **HYPOTES, ej verifierad**", "- **HYPOTHESIS, not verified**"))
    with ledger.open("a", encoding="utf-8") as handle:
        handle.write(f"| {today} | {version} | reviews/{out.name} | {summary.split(' → ')[0]} | {scenarios} | öppen |\n")
    return out, summary, 0


def cmd_track(args) -> int:
    """En mapp som följs över tid: intake + reviews/ + ledger.md."""
    out, message, code = track(args.project, args.provider, args.model)
    if out is not None:
        print(out)
    print(f"# {message}", file=sys.stderr)
    return code


def cmd_ingest(args) -> int:
    try:
        rows, skipped = ingest(args.paths, args.typ, args.kalla, Path(args.till),
                               args.bekrafta, args.max_bytes)
    except (ValueError, OSError) as error:
        print(f"ingest misslyckades: {error}", file=sys.stderr)
        return 1
    for row in rows:
        print(f"{row['typ']:5} {row['fil']}  ({row['bytes']} byte)")
    for path, reason in skipped:
        print(f"hoppade över {path}: {reason}", file=sys.stderr)
    print(f"# {len(rows)} nya, {len(skipped)} överhoppade", file=sys.stderr)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(prog="follow", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--lang", choices=("sv", "en"),
                        help="språk för intake, prompts och brief (annars FOLLOW_LANG)")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_intake = sub.add_parser("intake", help="Skapa ett ifyllbart frågebatteri.")
    p_intake.add_argument("--out", default="intake.md")
    p_intake.add_argument("--name", default="Nytt projekt")
    p_intake.add_argument("--from", dest="source", metavar="MAPP",
                          help="Fyll i ett utkast från en projektmapps dokument (kräver granskning).")
    p_intake.add_argument("--interactive", action="store_true",
                          help="Ställ frågorna i terminalen och spara efter varje svar.")
    p_intake.add_argument("--ai", action="store_true",
                          help="Låt en modell fylla utkastet från hela mappen (kräver --from).")
    p_intake.add_argument("--provider", choices=("auto", "ollama", "subq"), help="Endast med --ai.")
    p_intake.add_argument("--model", help="Endast med --ai.")
    p_review = sub.add_parser("review", help="Granska en ifylld intake och skriv en brief.")
    p_review.add_argument("intake")
    p_review.add_argument("--provider", choices=("auto", "ollama", "subq"))
    p_review.add_argument("--model")
    p_review.add_argument("--out")
    p_track = sub.add_parser("track", help="Följ en projektmapp över tid: intake, reviews, liggare.")
    p_track.add_argument("project")
    p_track.add_argument("--provider", choices=("auto", "ollama", "subq"))
    p_track.add_argument("--model")
    p_ingest = sub.add_parser("ingest", help="Lägg källor i underlaget med manifest.")
    p_ingest.add_argument("paths", nargs="+", metavar="FIL|MAPP")
    p_ingest.add_argument("--typ", required=True, choices=TYPES,
                          help="föreslagen klass: dok, team eller extern")
    p_ingest.add_argument("--kalla", required=True,
                          help="URL, commit eller annan proveniens för materialet")
    p_ingest.add_argument("--till", default=str(UNDERLAG), help="underlagsmapp")
    p_ingest.add_argument("--bekrafta", action="store_true",
                          help="markera klassificeringen som mänskligt bekräftad")
    p_ingest.add_argument("--max-bytes", type=int, default=5_000_000)
    args = parser.parse_args()
    if args.lang:
        os.environ["FOLLOW_LANG"] = args.lang
    if args.cmd == "intake":
        return cmd_intake(args)
    if args.cmd == "ingest":
        return cmd_ingest(args)
    if args.cmd == "track":
        return cmd_track(args)
    return cmd_review(args)


if __name__ == "__main__":
    sys.exit(main())
