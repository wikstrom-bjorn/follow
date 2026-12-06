"""Codex-generated structured response through Follow on Bjorn's exact intake.
No model/API provider is called; responses below were authored by Codex.
"""
import hashlib
import json
import sys
from contextlib import contextmanager
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CASE = Path(__file__).resolve().parent
INTAKE = CASE.parent / "bjorn" / "intake.md"
EXPECTED_INTAKE_SHA256 = "362d51660e7d9aca92d68680971862c3bd8907f9597ff70687c819defd4127ee"
RUN_ID = "CODEX-FOLLOW-AULA-2026-12-06-02"
sys.path.insert(0, str(ROOT))
import follow  # noqa: E402
import workshop  # noqa: E402

if hashlib.sha256(INTAKE.read_bytes()).hexdigest() != EXPECTED_INTAKE_SHA256:
    raise SystemExit("Björn-intake har ändrats; stoppar för att skydda jämförbarheten.")

response = {
    "questions": {"questions": [
        {"topic": "Data och kontrollgräns", "question": "Vilken exakt payload lämnar elevens enhet i cloud-läget, till vilken värd eller tjänst går den, vem kan komma åt den och vad loggas eller sparas?"},
        {"topic": "Tillgänglighet och reservväg", "question": "Vilka studieflöden fungerar utan nätverk eller när fjärr-GPU:n inte svarar, och kan eleven fortsätta med den lokala/offline-väg som README beskriver?"},
        {"topic": "Läranderesultat", "question": "Vilket belägg visar att ökad AI-tillgång leder till bättre förståelse jämfört med nuvarande väg, och inte bara fler AI-sessioner?"},
    ]},
    "cards": {"cards": [
        {"title":"Fjärrberäkning ändrar förtroendegränsen","refs":["D4","D5"],"assumption":"Issueförslaget säger att kursmaterial och frågor kan lämna den lokala datorn. Det framgår inte om fjärr-GPU:n är en instans som eleven själv kontrollerar eller en värdtjänst som tar emot prompts.","effect":"Eleven kan använda AI utan lokal GPU men samtidigt skicka kursmaterial eller frågor till en ny värd. Åtkomst, loggning och radering kan inte bedömas från intaken.","benefit":"Studenter utan kraftfull lokal hårdvara kan få tillgång till AI-funktionerna.","test":"Jämför samma syntetiska kursuppgift lokalt och via fjärr-GPU. Inspektera destination, payload, lagring och loggar; verifiera också att användaren får veta dataflödet före sändning.","decision":"Vänta med bred användning tills dataflöde, åtkomst och radering är dokumenterade och synliga för eleven.","paradox":"Fler studenter kan använda AI samtidigt som mindre av deras studiematerial stannar under den lokala kontroll som README beskriver.","kostnadsbarare":"Eleven bär kostnaden om studiematerial exponeras eller inte går att radera; nyttan av tillgång till modellen går också till eleven.","team_link":"T1"},
        {"title":"Hårdvarukravet byts mot nätberoende","refs":["D4","D5"],"assumption":"En fjärrmodell kräver en fungerande nätverksväg; intaken säger inte om lokal modell finns kvar som reserv efter införandet.","effect":"Elever med instabil eller begränsad uppkoppling kan förlora tutoråtkomst trots att de saknar kraftfull hårdvara. Ett avbrott kan bryta studieflödet om det inte går att återuppta lokalt.","benefit":"Kraftfull lokal hårdvara blir inte ett villkor för att prova AI-funktionen.","test":"Kör ett syntetiskt lektionstillfälle online, koppla sedan bort nätet mitt i flödet och jämför med lokal/offline-väg. Mät slutförande, återupptagning och förlorat arbete.","decision":"Begränsa utrullning om ett avbrott lämnar eleven utan fungerande reserv eller förstör pågående kursläge.","paradox":"Andelen användare med teknisk åtkomst kan öka medan tillförlitlig åtkomst blir mer beroende av nät och fjärrleverantör.","kostnadsbarare":"Elever med svag uppkoppling bär avbrott och omarbete; användare med stabil uppkoppling får den största nyttan.","team_link":"T1"},
        {"title":"Ökad AI-tillgång antas betyda bättre lärande","refs":["D1","D2"],"assumption":"Intaken anger som avsedd nytta att fler studenter kan använda AI-funktionerna. Den innehåller inget belägg för att ökad användning i sig förbättrar lärandet.","effect":"Om förbättrad svarstid eller fler AI-sessioner blir framgångsmått kan felaktiga eller pedagogiskt svaga förklaringar nå fler elever utan att läranderesultatet prövas.","benefit":"Studenter utan kraftfull lokal hårdvara kan få tillgång till AI-funktionerna.","test":"Ge samma syntetiska kursmaterial och uppgifter till lokal och fjärrmodell. Låt en blind bedömare granska korrekthet och pedagogisk användbarhet; pröva även om eleven löser en ny närliggande uppgift efteråt.","decision":"Gå inte vidare på enbart användning eller svarshastighet om fjärrvägen inte visar tillräcklig korrekthet och lärandenytta mot jämförelsevägen.","paradox":"AI-användning kan öka samtidigt som förståelse och korrekthet står stilla eller försämras.","kostnadsbarare":"Elever bär kostnaden av att lära in felaktiga svar; projektet kan få ökad användning, men detta underlag visar inte vem som får ekonomisk nytta.","team_link":"T1"}
    ]},
    "obduktion": {"obduktion": [
        {"orsak":"Fjärr-GPU lanseras utan att elever förstår skillnaden mellan lokal lagring och material som skickas till modellen.","drabbad":"Studenter som använder egna anteckningar, slides eller provmaterial.","tidig_signal":"Elever tror att materialet stannar lokalt trots att en fjärrmodell behandlar prompten.","test":"Spåra en hel syntetisk studiekörning och jämför faktisk payload med informationen som visas före sändning."},
        {"orsak":"Funktionen tar bort ett hårdvaruhinder men kräver stabil nätanslutning och saknar återgång till lokalt läge.","drabbad":"Studenter med begränsad eller instabil uppkoppling.","tidig_signal":"Avbrutna lektioner kan inte återupptas efter nät- eller leverantörsavbrott.","test":"Kör avbrottsprov mitt i en syntetisk lektion och verifiera lokal fortsättning eller säker återupptagning."},
        {"orsak":"Teamet tolkar fler AI-sessioner som bevis för bättre lärande och skalar upp utan att jämföra svarens kvalitet.","drabbad":"Studenter som använder AI-förklaringar för att lära kursinnehåll.","tidig_signal":"Användning och svarstid rapporteras men korrekthet och elevens förmåga att lösa nya uppgifter saknas.","test":"Blindgranska jämförbara lokala och fjärrgenererade förklaringar och pröva elevens förståelse på en ny närliggande uppgift."}
    ]}
}

@contextmanager
def codex_scope(provider=None, model=None):
    yield "Codex/GPT-6 direct response; no Follow provider call"

def codex_call(prompt, schema):
    return response[next(iter(schema["properties"]))]

workshop.call = codex_call
follow.provider_scope = codex_scope
brief, summary = follow.run_review(INTAKE, None, None)
if brief is None:
    raise SystemExit(summary)
brief = brief.replace(f"**Modell:** {workshop.MODEL}", "**Modell:** Codex/GPT-6 direct response; no API call")
brief = brief.replace("**Fall:** Aula – cloud GPU (issue #98)", f"**Case-ID:** `{RUN_ID}` · **Motor:** Codex/GPT-6 · **Intake SHA-256:** `{EXPECTED_INTAKE_SHA256}`\n\n**Fall:** Aula – cloud GPU (issue #98)")
(CASE / "codex-same-intake-brief.md").write_text(brief, encoding="utf-8")
(CASE / "codex-same-intake-response.json").write_text(json.dumps({
    "run_id": RUN_ID,
    "engine": "Codex/GPT-6 direct response",
    "follow_provider_call": False,
    "response": response,
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
trace = {
    "run_id": RUN_ID,
    "case": "aula-cloud-gpu-issue-98",
    "engine": "Codex/GPT-6 direct response",
    "routing": "structured Codex response injected into follow.run_review; no Ollama/SubQ/API call",
    "date": date.today().isoformat(),
    "follow_commit": "c80abe5",
    "aula_commit": "e4fba0c",
    "aula_version": "0.2.11",
    "intake_path": "../bjorn/intake.md",
    "intake_sha256": EXPECTED_INTAKE_SHA256,
    "intake_counts": {"documented": 5, "team": 1, "unknown": 31},
    "outcome": summary,
    "limitations": [
        "Codex authored structured answers in this agent session; this is not a Follow provider integration.",
        "Codex had previously read Bjorn's Qwen post-review notes; the run is not blind.",
        "One run, one case; no independent adjudicator and no observed real-world effect.",
    ],
}
(CASE / "codex-same-intake-trace.json").write_text(json.dumps(trace, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(summary)
print(CASE / "codex-same-intake-brief.md")
