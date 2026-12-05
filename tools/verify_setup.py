from pathlib import Path
from urllib.parse import urlparse
import csv, json, re

r=Path(__file__).resolve().parent.parent
with (r/"research/kallor.csv").open() as f:
    sources=list(csv.DictReader(f))
assert len(sources) >= 10 and len(set(x["id"] for x in sources)) == len(sources)
assert all(urlparse(x["url"]).scheme=="https" and x["begransning"] and x["granskad"] for x in sources)
d=json.loads((r/"data/fall.json").read_text())
assert d["syntetiskt"] is True
cases=d["fall"]
ids={x["id"] for x in cases}
assert len(cases)>=5 and len(ids)==len(cases)
assert all(x["möte"] and x["förväntat"]["status"] and x["kontroll"] for x in cases)
assert any(x["förväntat"]["beslut"] is None for x in cases)
x=json.loads((r/"data/aterprov.json").read_text())
assert x["status"]=="ej_kord"
for item in x["fynd"]:
    assert item["fall_id"] in ids and set(item["aterprov"]) <= ids
    assert item["version"] != item["atgard"]["version"]
    assert item["status"] != "verifierat" or item["korningar"]
# Körprotokollet får fyllas. Rubriken måste vara intakt och varje rad måste
# vara spårbar: id, metod, utfall, datum och ett underlag som finns.
REQUIRED = {"korning_id", "fall_id", "metod", "utfall", "datum", "underlag_ref"}
with (r/"data/matprotokoll.csv").open() as handle:
    reader = csv.DictReader(handle)
    assert REQUIRED <= set(reader.fieldnames or []), reader.fieldnames
    rows = list(reader)
for row in rows:
    assert all((row.get(k) or "").strip() for k in REQUIRED), row
    if row["underlag_ref"]:
        assert (r/row["underlag_ref"]).exists(), row["underlag_ref"]
for m in r.rglob("*.md"):
    for ref in re.findall(r"\]\(([^)#]+)", m.read_text()):
        if not urlparse(ref).scheme:
            assert (m.parent/ref).exists(), (m,ref)
print(f"OK: {len(sources)} källor, {len(cases)} syntetiska fall, giltiga länkar och spårbart körprotokoll ({len(rows)} körningar).")
