#!/usr/bin/env python3
"""Lokal granskningsyta för Follow: intake, körning, briefs, liggare och diff.

    python3 serve.py [--project .] [--port 8765]

Binder bara till 127.0.0.1. Filerna i follow/ är sanningen; sidan läser och
skriver dem, inget mer. En granskning i taget, i bakgrunden.
"""
from __future__ import annotations

import argparse
import difflib
import html
import json
import re
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import follow  # noqa: E402

STATUS = ("DOK", "TEAM", "OKÄNT")
JOB = {"running": False, "provider": None, "model": None, "started": None,
       "result": None, "error": None}
JOB_LOCK = threading.Lock()


def follow_dir(root: Path) -> Path:
    return Path(root).resolve() / "follow"


def load_intake(root: Path) -> tuple[str, list[dict]]:
    path = follow_dir(root) / "intake.md"
    if not path.exists():
        raise FileNotFoundError(path)
    text = path.read_text(encoding="utf-8")
    header = next((line for line in text.splitlines() if line.startswith("# Intake")), "")
    name = header.split("–", 1)[1].strip() if "–" in header else Path(root).name
    return name, follow.parse_intake(text)


def save_intake(root: Path, form: dict) -> int:
    """Skriv tillbaka svaren från formuläret. Tomt svar blir alltid OKÄNT."""
    path = follow_dir(root) / "intake.md"
    name, entries = load_intake(root)
    changed = 0
    for i, entry in enumerate(entries):
        answer = (form.get(f"answer{i}") or [""])[0].strip()
        status = (form.get(f"status{i}") or ["OKÄNT"])[0].strip().upper()
        if status not in STATUS or not answer:
            status = "OKÄNT"
        if answer != entry["answer"] or status != entry["status"]:
            changed += 1
        entry["answer"] = answer
        entry["status"] = status
    path.write_text(follow.render(entries, name), encoding="utf-8")
    return changed


def reviews(root: Path) -> list[str]:
    folder = follow_dir(root) / "reviews"
    if not folder.is_dir():
        return []
    return sorted(p.name for p in folder.glob("*.md") if p.is_file())


def review_path(root: Path, name: str) -> Path:
    """Bara namnen som faktiskt ligger i reviews/ får läsas."""
    if name not in reviews(root):
        raise ValueError("okänd granskning")
    return follow_dir(root) / "reviews" / name


def ledger(root: Path) -> str:
    path = follow_dir(root) / "ledger.md"
    return path.read_text(encoding="utf-8") if path.exists() else ""


def diff_reviews(root: Path, first: str, second: str) -> str:
    a = review_path(root, first).read_text(encoding="utf-8").splitlines()
    b = review_path(root, second).read_text(encoding="utf-8").splitlines()
    return "\n".join(difflib.unified_diff(a, b, fromfile=first, tofile=second, lineterm=""))


def review_number(root: Path, name: str) -> int:
    """Nummer från liggaren (1, 2, 3 …). Append-only, så numret är stabilt."""
    rows = [line for line in ledger(root).splitlines() if line.startswith("|")]
    for index, line in enumerate(rows[2:], 1):  # hoppa rubrik och avgränsare
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) >= 3 and Path(cells[2]).name == name:
            return index
    names = reviews(root)
    return names.index(name) + 1 if name in names else 0


def _wrap(text: str, width: int) -> list[str]:
    words, line, out = text.split(), "", []
    for word in words:
        if line and len(line) + 1 + len(word) > width:
            out.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    out.append(line)
    return out


def pdf_lines(text: str, width: int = 90) -> list[str]:
    """Briefens markdown till läsbara textrader."""
    lines = []
    for raw in text.splitlines():
        row = raw.rstrip()
        if row.startswith("|"):
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            if any(cells) and all(set(cell) <= set("-: ") for cell in cells):
                continue
            row = " · ".join(cell for cell in cells if cell)
        row = re.sub(r"^#{1,6}\s*", "", row)
        row = row.replace("**", "").replace("`", "")
        lines += _wrap(row, width) if row else [""]
    return lines


def _pdf_text(x: int, y: int, size: int, text: str, bold: bool = False) -> bytes:
    font = b"/F2" if bold else b"/F1"
    data = text.encode("cp1252", errors="replace")
    data = data.replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")
    return (b"BT " + font + b" " + str(size).encode() + b" Tf " +
            str(x).encode() + b" " + str(y).encode() + b" Td (" + data + b") Tj ET\n")


def make_pdf(title: str, lines: list[str]) -> bytes:
    """Minimal PDF med Helvetica och WinAnsi – stdlib räcker, inga beroenden."""
    width, height, margin, leading = 595, 842, 50, 14
    per_page = int((height - 2 * margin - 3 * leading) // leading)
    chunks = [lines[i:i + per_page] for i in range(0, len(lines), per_page)] or [[]]
    streams = []
    for number, chunk in enumerate(chunks, 1):
        y = height - margin
        parts = []
        if number == 1:
            parts.append(_pdf_text(margin, y, 16, title[:55], bold=True))
            y -= 2 * leading
        parts.append(_pdf_text(margin, y, 8, f"sida {number} av {len(chunks)}"))
        y -= leading
        for line in chunk:
            parts.append(_pdf_text(margin, y, 10, line))
            y -= leading
        streams.append(b"".join(parts))
    objects = {
        1: b"<< /Type /Catalog /Pages 2 0 R >>",
        2: (b"<< /Type /Pages /Kids ["
            + b" ".join(f"{5 + 2 * i} 0 R".encode() for i in range(len(streams)))
            + b"] /Count " + str(len(streams)).encode() + b" >>"),
        3: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
        4: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>",
    }
    for i, stream in enumerate(streams):
        page = 5 + 2 * i
        objects[page] = (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {width} {height}] "
                         f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> "
                         f"/Contents {page + 1} 0 R >>").encode()
        objects[page + 1] = (b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n"
                             + stream + b"endstream")
    out = bytearray(b"%PDF-1.4\n")
    offsets = {}
    for oid in sorted(objects):
        offsets[oid] = len(out)
        out += f"{oid} 0 obj\n".encode() + objects[oid] + b"\nendobj\n"
    xref = len(out)
    size = max(objects) + 1
    out += f"xref\n0 {size}\n".encode() + b"0000000000 65535 f \n"
    for oid in range(1, size):
        out += f"{offsets[oid]:010d} 00000 n \n".encode()
    out += f"trailer\n<< /Size {size} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    return bytes(out)


def job_status() -> dict:
    with JOB_LOCK:
        return dict(JOB)


def job_start(root: Path, provider: str, model: str | None) -> bool:
    """Starta en track-körning om ingen redan pågår. En åt gången: modellvalet
    i workshop är processglobalt."""
    with JOB_LOCK:
        if JOB["running"]:
            return False
        JOB.update(running=True, provider=provider, model=model,
                   started=time.strftime("%H:%M:%S"), result=None, error=None)
    threading.Thread(target=_job_run, args=(root, provider, model), daemon=True).start()
    return True


def _job_run(root: Path, provider: str, model: str | None) -> None:
    try:
        out, message, code = follow.track(root, provider, model)
        JOB["result"] = {"out": str(out) if out else None, "message": message,
                         "code": code}
    except Exception as error:  # visas i ytan i stället för att dö tyst
        JOB["error"] = f"{type(error).__name__}: {error}"
    finally:
        JOB["running"] = False


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def md(text: str) -> str:
    """Liten markdown för briefen: rubriker, listor, tabeller, citat, fetstil."""
    out, table, items = [], [], []

    def flush_table():
        if table:
            out.append("<table>" + "".join(table) + "</table>")
            table.clear()

    def flush_list():
        if items:
            out.append("<ul>" + "".join(items) + "</ul>")
            items.clear()

    for line in text.splitlines():
        row = line.rstrip()
        if row.startswith("|"):
            flush_list()
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            if any(cells) and all(set(cell) <= set("-: ") for cell in cells):
                continue
            table.append("<tr>" + "".join(f"<td>{inline(cell)}</td>" for cell in cells) + "</tr>")
            continue
        flush_table()
        if row.startswith("- "):
            items.append(f"<li>{inline(row[2:])}</li>")
            continue
        flush_list()
        if row.startswith("### "):
            out.append(f"<h3>{inline(row[4:])}</h3>")
        elif row.startswith("## "):
            out.append(f"<h2>{inline(row[3:])}</h2>")
        elif row.startswith("# "):
            out.append(f"<h1>{inline(row[2:])}</h1>")
        elif row.startswith("> "):
            out.append(f"<blockquote>{inline(row[2:])}</blockquote>")
        elif row:
            out.append(f"<p>{inline(row)}</p>")
    flush_table()
    flush_list()
    return "\n".join(out)


STYLE = """
body{font:15px/1.5 system-ui,sans-serif;margin:0;background:#faf9f7;color:#1d1d1b}
header{background:#1d1d1b;color:#faf9f7;padding:.8rem 1.5rem}
header h1{margin:0;font-size:1.1rem}
main{max-width:1100px;margin:0 auto;padding:1.5rem}
h2{margin-top:2rem;border-bottom:1px solid #ddd;padding-bottom:.3rem}
table{border-collapse:collapse;width:100%;margin:.5rem 0}
td,th{border-bottom:1px solid #e5e2dd;padding:.4rem;vertical-align:top;text-align:left}
td.q{width:45%}
textarea{width:100%;font:inherit}
select{font:inherit}
button{margin-top:.5rem;padding:.4rem .9rem;font:inherit}
pre{background:#f1efea;padding:.8rem;overflow:auto;white-space:pre-wrap}
.md{background:#fff;border:1px solid #e5e2dd;padding:1rem 1.5rem}
.md table td{border:1px solid #e5e2dd}
blockquote{border-left:3px solid #bbb;margin:0;padding-left:.8rem;color:#555}
.ok{color:#12632f}.fel{color:#8c1d1d}.run{color:#7a4b00}
nav a{color:inherit;margin-right:1rem}
"""


def shell(title: str, body: str, refresh: bool = False) -> str:
    meta = '<meta http-equiv="refresh" content="5">' if refresh else ""
    return (f'<!doctype html><html lang="sv"><head><meta charset="utf-8">'
            f'<title>{html.escape(title)}</title>{meta}<style>{STYLE}</style></head>'
            f'<body><header><h1>Follow – granskningsyta</h1></header>'
            f'<main>{body}</main></body></html>')


def job_html() -> tuple[str, bool]:
    job = job_status()
    if job["running"]:
        model = f" {html.escape(job['model'])}" if job["model"] else ""
        return (f'<p class="run">Kör {html.escape(job["provider"] or "")}{model} '
                f'sedan {job["started"]} – sidan laddas om.</p>'), True
    if job["result"]:
        result = job["result"]
        return (f'<p class="ok">Klar: {html.escape(result["message"])} '
                f'{html.escape(result["out"] or "")}</p>'), False
    if job["error"]:
        return f'<p class="fel">Fel: {html.escape(job["error"])}</p>', False
    return "", False


def page(root: Path) -> str:
    try:
        name, entries = load_intake(root)
    except FileNotFoundError:
        name, entries = Path(root).name, []
    job, refresh = job_html()

    rows = []
    for i, entry in enumerate(entries):
        options = "".join(
            f'<option value="{status}"{" selected" if entry["status"] == status else ""}>'
            f'{status}</option>' for status in STATUS)
        rows.append(
            f'<tr><td class="q"><b>{html.escape(entry["section"])}</b><br>'
            f'{html.escape(entry["question"])}</td>'
            f'<td><textarea name="answer{i}" rows="2">{html.escape(entry["answer"])}'
            f'</textarea><select name="status{i}">{options}</select></td></tr>')
    intake = (f'<form method="post" action="/intake"><table>{"".join(rows)}</table>'
              f'<button>Spara intake</button></form>'
              if rows else
              '<p>Ingen intake än. Kör <code>follow intake</code> eller '
              '<code>follow_track</code> först.</p>')

    names = reviews(root)
    review_list = "".join(
        f'<li><a href="/brief?name={quote(name)}">{html.escape(name)}</a> · '
        f'<a href="/pdf?name={quote(name)}">PDF</a></li>'
        for name in names) or "<li>Inga granskningar än.</li>"
    options = "".join(f'<option>{html.escape(name)}</option>' for name in names)
    diff = (f'<form action="/diff" method="get">Jämför <select name="a">{options}</select> '
            f'med <select name="b">{options}</select> <button>Visa diff</button></form>'
            if len(names) >= 2 else "")
    run = ('<form method="post" action="/run">'
           '<label>Leverantör <select name="provider">'
           '<option value="ollama">ollama</option><option value="subq">subq</option>'
           '</select></label> '
           '<label>Modell <input name="model" placeholder="qwen3.5 eller subq-savant-1.4">'
           '</label> <button>Kör granskning</button></form>')

    body = (f"<h2>Intake – {html.escape(name)}</h2>{intake}"
            f"<h2>Körning</h2>{job}{run}"
            f"<h2>Granskningar</h2><ul>{review_list}</ul>{diff}"
            f"<h2>Liggare</h2><pre>{html.escape(ledger(root))}</pre>")
    return shell("Follow", body, refresh=refresh)


def brief_page(root: Path, name: str, text: str) -> str:
    names = reviews(root)
    options = "".join(f'<option>{html.escape(n)}</option>' for n in names)
    diff = (f'<form action="/diff" method="get"><select name="a">{options}</select> '
            f'mot <select name="b">{options}</select> <button>Visa diff</button></form>')
    body = (f'<p><a href="/">← tillbaka</a> · '
            f'<a href="/pdf?name={quote(name)}">PDF för teamet</a></p>'
            f'<h2>{html.escape(name)}</h2>{diff}<div class="md">{md(text)}</div>')
    return shell(name, body)


class FollowServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address, root: Path):
        self.follow_root = Path(root).resolve()
        super().__init__(address, Handler)


class Handler(BaseHTTPRequestHandler):
    server_version = "follow-serve"

    def log_message(self, format, *args):
        sys.stderr.write("%s %s\n" % (self.address_string(), format % args))

    def _send(self, code: int, text: str, ctype: str = "text/html; charset=utf-8"):
        data = text.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        root = self.server.follow_root
        url = urlparse(self.path)
        if url.path == "/":
            return self._send(200, page(root))
        if url.path == "/api/job":
            return self._send(200, json.dumps(job_status(), ensure_ascii=False),
                              "application/json; charset=utf-8")
        if url.path == "/brief":
            name = (parse_qs(url.query).get("name") or [""])[0]
            try:
                path = review_path(root, name)
            except ValueError:
                return self._send(404, "okänd granskning")
            return self._send(200, brief_page(root, name, path.read_text(encoding="utf-8")))
        if url.path == "/diff":
            query = parse_qs(url.query)
            first = (query.get("a") or [""])[0]
            second = (query.get("b") or [""])[0]
            try:
                text = diff_reviews(root, first, second)
            except ValueError:
                return self._send(404, "okänd granskning")
            return self._send(200, shell("Diff", f"<pre>{html.escape(text)}</pre>"))
        if url.path == "/pdf":
            name = (parse_qs(url.query).get("name") or [""])[0]
            try:
                path = review_path(root, name)
            except ValueError:
                return self._send(404, "okänd granskning")
            number = review_number(root, name)
            pdf = make_pdf(f"Follow – granskning {number}",
                           pdf_lines(path.read_text(encoding="utf-8")))
            self.send_response(200)
            self.send_header("Content-Type", "application/pdf")
            self.send_header("Content-Disposition",
                             f'attachment; filename="follow-{number:02d}-{path.stem}.pdf"')
            self.send_header("Content-Length", str(len(pdf)))
            self.end_headers()
            self.wfile.write(pdf)
            return
        return self._send(404, "hittades inte")

    def do_POST(self):
        root = self.server.follow_root
        if not self._same_origin():
            return self._send(403, "fel ursprung")
        length = int(self.headers.get("Content-Length") or 0)
        if length > 2_000_000:
            return self._send(413, "för stort")
        form = parse_qs(self.rfile.read(length).decode("utf-8"))
        url = urlparse(self.path)
        if url.path == "/intake":
            try:
                save_intake(root, form)
            except FileNotFoundError:
                return self._send(404, "ingen intake")
        elif url.path == "/run":
            provider = (form.get("provider") or ["ollama"])[0]
            if provider not in ("ollama", "subq"):
                return self._send(400, "okänd leverantör")
            model = (form.get("model") or [""])[0].strip() or None
            job_start(root, provider, model)
        else:
            return self._send(404, "hittades inte")
        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()

    def _same_origin(self) -> bool:
        origin = self.headers.get("Origin")
        if not origin:
            return True
        host = self.headers.get("Host", "")
        return origin in (f"http://{host}", f"https://{host}")


def make_server(root: Path, port: int = 8765) -> FollowServer:
    """Bara localhost: ytan får inte nås utifrån."""
    return FollowServer(("127.0.0.1", port), root)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", default=".", help="projektmapp med follow/")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    root = Path(args.project).expanduser().resolve()
    if not root.is_dir():
        print(f"{root} är ingen mapp", file=sys.stderr)
        return 2
    server = make_server(root, args.port)
    print(f"http://127.0.0.1:{server.server_port}/  ({root})", file=sys.stderr)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
