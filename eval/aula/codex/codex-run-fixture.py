"""Local pipeline check with handwritten responses; this is not an LLM run."""
import sys
from contextlib import contextmanager
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
import follow
import workshop

cards = [
 {"title":"Datagränsen flyttar med GPU:n","refs":["D5","D6"],"assumption":"Om användarens valda cloud GPU hanterar en tutoruppgift får den åtminstone det underlag som uppgiften kräver; exakt payload, loggning och retention är okända.","effect":"Kursmaterial eller elevfrågor kan behandlas i fjärrmiljön. Om gräns eller radering är oklar kan eleven inte avgöra vad som lämnade enheten eller få det borttaget.","benefit":"Studenter med begränsad lokal hårdvara kan få tillgång till större modeller.","test":"Jämför lokal och cloud-körning på samma syntetiska kursuppgift. Mät vad som lämnar klienten, vad som skrivs i serverloggar och om material kan raderas; granska även svarskvalitet.","decision":"Pausa eller begränsa funktionen om payload, loggar, åtkomst eller radering inte kan visas tydligt för användaren före anslutning.","paradox":"Andelen slutförda uppgifter kan stiga samtidigt som mer elevmaterial lämnar den egna enheten utan att eleven förstår var det hamnar.","kostnadsbarare":"Eleven bär kostnaden för materialexponering och eventuell återställning; nyttan med större modeller tillfaller också eleven.","team_link":None},
 {"title":"En aktiv instans fortsätter kosta","refs":["D2","D7"],"assumption":"Om hyrd instans inte stängs när studierna är klara kan kostnad fortsätta uppstå; issueförslaget nämner hantering och visning av timkostnad men ingen beslutad avstängning eller kostnadsgräns.","effect":"En student eller familj kan mötas av en kostnad som inte motsvarar den upplevda användningen, särskilt om instansen glöms aktiv.","benefit":"Studenter kan använda kraftfullare modeller utan att köpa egen GPU.","test":"Jämför manuell avstängning med föreslagen automatisk avstängning efter inaktivitet. Mät aktiva instanstimmar, fakturerat belopp, avbrutna uppgifter och om användaren såg och bekräftade kostnaden.","decision":"Begränsa utrullning om användaren inte kan se pågående kostnad eller stoppa instansen själv.","paradox":"Fler lyckade AI-uppgifter kan se ut som bättre tillgänglighet medan kostnaden fortsätter efter att användaren slutat studera.","kostnadsbarare":"Studenten eller familjen betalar; molnleverantören får intäkt även när den hyrda resursen står oanvänd.","team_link":None},
 {"title":"Molnvägen blir enda vägen som fungerar","refs":["D8","D9"],"assumption":"Om cloud GPU blir märkbart snabbare eller bättre kan användaren börja förlita sig på den trots att nuvarande produkt också beskriver lokala modeller och andra AI-leverantörer.","effect":"Vid nätverksfel, leverantörsavbrott eller kontoproblem kan studier avbrytas; en kvarvarande lokal reserv kan ge annan kvalitet eller saknas för den aktuella kursuppgiften.","benefit":"Fler kan använda en kraftfull modell på egen hårdvara.","test":"Jämför samma studieflöde med cloud GPU tillgänglig och bortkopplad, samt med dokumenterad lokal reserv. Mät om eleven kan fortsätta, vilka funktioner som faller bort och om återupptagning bevarar kursläge.","decision":"Pausa bred utrullning om avbrott ger dataförlust eller om den utlovade reservvägen inte klarar ett definierat grundflöde.","paradox":"Genomsnittlig svarstid kan förbättras när molnet fungerar samtidigt som fler studiesessioner blir beroende av en extern tjänst.","kostnadsbarare":"Studenten bär avbrott och omställningsarbete; familj eller skola kan bära följdkostnaden om studietid måste ersättas.","team_link":None},
]
questions = {"questions":[
 {"topic":"Dataflöde","question":"Vilka delar av kursmaterial och elevfrågor lämnar datorn vid cloud inference, och vilka loggas, hur länge och av vem?"},
 {"topic":"Kostnadskontroll","question":"Vem skapar och betalar cloud-instansen, och vilka spärrar hindrar kostnad efter att eleven slutat använda den?"},
 {"topic":"Reservväg","question":"Kan eleven fortsätta ett grundläggande studieflöde när cloud GPU, nätverket eller kontot inte fungerar?"},
]}
premortem = {"obduktion":[
 {"orsak":"Cloud-integrationen lanseras med otydlig payload och serverretention; elever antar att lokal datalagring betyder att även AI-bearbetningen stannar lokalt.","drabbad":"Elever vars kursmaterial eller frågor innehåller personliga uppgifter, samt vårdnadshavare eller lärare som inte förstår dataflödet.","tidig_signal":"Frågor från användare om var material behandlas eller varför data syns i leverantörsloggar.","test":"Gör en payload- och logggranskning med syntetiskt kursmaterial och verifiera radering före pilot."},
 {"orsak":"En hyrd instans lämnas aktiv efter ett studiepass och skapar en oväntad kostnad.","drabbad":"Elever och familjer med begränsad betalningsmarginal.","tidig_signal":"Aktiva instanser utan motsvarande aktiv session eller användaren kan inte se ackumulerad kostnad.","test":"Prova avstängningsflöde, synlig kostnadsvisning och stoppmöjlighet i kontrollerade testkonton."},
 {"orsak":"Molnmodellen blir enda vägen som klarar en kursuppgift, och avbrott stoppar elever mitt i ett studiepass.","drabbad":"Elever med instabil uppkoppling eller utan fungerande lokal modell.","tidig_signal":"Uppgifter som inte kan återupptas efter tappad anslutning eller lokal reserv som inte klarar grundflödet.","test":"Kör ett avbrottsprov på syntetiskt material och kontrollera återupptagning samt dokumenterad reservväg."},
]}
responses = {"questions": questions, "cards": {"cards": cards}, "obduktion": premortem}

def fixture_call(prompt, schema):
    return responses[next(iter(schema["properties"]))]

@contextmanager
def fixture_scope(provider=None, model=None):
    yield "handwritten-fixture (not a model)"

workshop.call = fixture_call
follow.provider_scope = fixture_scope
text, summary = follow.run_review(Path(__file__).resolve().parent / 'codex-intake.md', None, None)
if text is None:
    raise SystemExit(summary)
text = text.replace(f'**Modell:** {workshop.MODEL}', '**Modell:** handskriven svar-fixture (ingen modellkörning)')
text = text.replace('**Fall:** Aula: proposed cloud GPU support (issue #98)', '**Case-ID:** `CODEX-FOLLOW-AULA-2026-12-06-01` · **Granskare:** Codex\n\n**Fall:** Aula: proposed cloud GPU support (issue #98)')
out = Path(__file__).resolve().parent / 'codex-brief-fixture.md'
out.write_text(text, encoding='utf-8')
print(summary)
print(out)
