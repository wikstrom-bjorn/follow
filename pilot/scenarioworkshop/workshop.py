"""Avgränsat lokalt prov. Ingen webbtrafik, inga riktiga användare."""
import argparse, copy, json, os, pathlib, re, sys, time, urllib.request
from lang import lang, tr

ROOT=pathlib.Path(__file__).resolve().parent
MODEL=os.environ.get("FOLLOW_MODEL","mimo-v2.6:latest")
SUBQ_MODEL=os.environ.get("FOLLOW_SUBQ_MODEL","subq-savant-1.4")
SUBQ_URL=os.environ.get("FOLLOW_SUBQ_URL","https://api.subq.ai/v1/responses")
PROVIDER=os.environ.get("FOLLOW_PROVIDER","ollama")
raw=[]
def record_schema(key, props):
    return {"type":"object","properties":{key:{"type":"array","minItems":3,"maxItems":3,"items":{"type":"object","properties":props,"required":list(props),"additionalProperties":False}}},"required":[key],"additionalProperties":False}

TEXT={"type":"string","minLength":1}
CARD_TEXT=("title","assumption","effect","benefit","test","decision","paradox","kostnadsbarare",
           "bikosiation","mekanism","tid_nara","tid_lang","direkt","indirekt","tredje_part",
           "samhalle","indikator","motbevis")
CARD_SCHEMA=record_schema("cards",{**{k:TEXT for k in CARD_TEXT},"refs":{"type":"array","minItems":1,"items":TEXT},"team_link":{"anyOf":[TEXT,{"type":"null"}]},"konfidens":{"type":"string","enum":["låg","medel","hög"]},"reversibel":{"type":"string","enum":["ja","nej","delvis"]}})
QUESTION_SCHEMA=record_schema("questions",{"topic":TEXT,"question":TEXT})
PREMORTEM_SCHEMA=record_schema("obduktion",{**{k:TEXT for k in ("orsak","drabbad","tidig_signal","test")}})

def call(prompt,schema):
    if PROVIDER not in {"ollama","subq"}:
        raise ValueError(f"okänd leverantör: {PROVIDER!r} (välj ollama eller subq)")
    if PROVIDER=="subq":
        return call_subq(prompt,schema)
    body={"model":MODEL,"stream":False,"think":False,"format":schema,"options":{"temperature":0,"seed":42,"num_predict":int(os.environ.get("FOLLOW_NUM_PREDICT","2048")),"num_ctx":int(os.environ.get("FOLLOW_NUM_CTX","8192"))},"messages":[{"role":"user","content":prompt}]}
    req=urllib.request.Request("http://127.0.0.1:11434/api/chat",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
    t=time.monotonic()
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req,timeout=140) as r:
        a=json.load(r)
    raw.append({"prompt":prompt,"svar":a["message"]["content"],"sek":round(time.monotonic()-t,2),"done":a.get("done_reason")})
    if a.get("done_reason")!="stop":
        raise ValueError("Avbrutet modellsvar.")
    return json.loads(a["message"]["content"])

def call_subq(prompt,schema):
    key=os.environ.get("SUBQ_API_KEY")
    if not key:
        raise ValueError("SUBQ_API_KEY saknas i miljön.")
    body={"model":SUBQ_MODEL,"input":prompt,"text":{"format":{"type":"json_schema","name":"svar","schema":schema}}}
    req=urllib.request.Request(SUBQ_URL,data=json.dumps(body).encode(),headers={"Content-Type":"application/json","Authorization":"Bearer "+key})
    t=time.monotonic()
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req,timeout=300) as r:
        a=json.load(r)
    text="".join(p.get("text","") for item in a.get("output",[]) if item.get("type")=="message" for p in item.get("content",[]) if p.get("type")=="output_text")
    raw.append({"prompt":prompt,"svar":text,"sek":round(time.monotonic()-t,2),"done":a.get("status"),"modell":a.get("model"),"usage":a.get("usage")})
    if a.get("status")!="completed":
        raise ValueError("Avbrutet modellsvar.")
    text=text.strip()
    if text.startswith("```"):
        text=re.sub(r"^```[a-zA-Z]*\s*|\s*```$","",text).strip()
    return json.loads(text)

def apply(base,changes):
    prior=copy.deepcopy(base)
    ids={s["id"] for s in prior["sources"]}
    ids.update(t["id"] for t in prior["team"])
    events=[]
    for c in changes:
        kind=c.get("kind")
        refs=c.get("refs")
        if kind not in {"add","correct","dispute","propose"} or not isinstance(c.get("text"),str) or not c["text"].strip():
            raise ValueError("Ändringen måste vara ett namngivet tillägg, en rättelse, en invändning eller ett scenario.")
        if not isinstance(refs,list) or any(r not in ids for r in refs):
            raise ValueError("Okänd källreferens.")
        if kind=="correct" and c.get("target") not in {t["id"] for t in prior["team"]}:
            raise ValueError("Rättelse får inte skriva över dokumentkällan.")
        if kind=="dispute" and not c.get("reason","").strip():
            raise ValueError("Invändning ska motiveras.")
        events.append({**c,"id":f"E{len(events)+1}","evidence_status":"teamuppgift","review":"öppen"})
    superseded={x["target"]:x["id"] for x in events if x["kind"]=="correct"}
    for t in prior["team"]:
        if t["id"] in superseded: t["replaced_by"]=superseded[t["id"]]
    return {**prior,"events":events}

_NUM_TOKEN = re.compile(r"\d{1,3}(?:[ \u00a0]\d{3})+(?:[.,]\d+)?|\d+(?:[.,]\d+)?")
_TENS = {"tjugo": "20", "trettio": "30", "fyrtio": "40", "femtio": "50",
         "sextio": "60", "sjuttio": "70", "åttio": "80", "nittio": "90"}
_UNITS = {"en": "1", "ett": "1", "två": "2", "tre": "3", "fyra": "4",
          "fem": "5", "sex": "6", "sju": "7", "åtta": "8", "nio": "9"}
_NUM_WORDS = {"noll": "0", "tio": "10", "elva": "11", "tolv": "12", "tretton": "13",
              "fjorton": "14", "femton": "15", "sexton": "16", "sjutton": "17",
              "arton": "18", "nitton": "19", "hundra": "100", "tusen": "1000",
              **_TENS, **_UNITS}
_UNIT = (r"(?:%|procent|dag(?:ar)?|dygn|vecka|veckor|timme|timmar|månad(?:er)?|år|"
         r"kronor|kr|person(?:er)?|användare|minut(?:er)?|sekund(?:er)?)")
_WORD_UNIT = re.compile(r"\b([a-zåäö]+)\s+(" + _UNIT + r")\b", re.IGNORECASE)


def _number_tokens(text):
    """Mängd av tal som de står skrivna, med normaliserade avgränsare.

    "1 500" blir "1500" och "1,5" matchar "1.5". Delsträngar räknas inte:
    "3" är inte talet i "2026-12-03".
    """
    out = set()
    for token in _NUM_TOKEN.findall(text):
        token = token.replace(" ", "").replace("\u00a0", "")
        out.update({token, token.replace(",", "."), token.replace(".", ",")})
    return out


def _word_value(word):
    if word in _NUM_WORDS:
        return _NUM_WORDS[word]
    for tens, value in _TENS.items():
        if word.startswith(tens) and word[len(tens):] in _UNITS:
            return str(int(value) + int(_UNITS[word[len(tens):]]))
    return None


def _referenced_texts(card, state):
    """Underlaget kortet faktiskt hänvisar till, inte hela projektet."""
    docs = {x["id"]: x["text"] for x in state["sources"]}
    claims = {t["id"]: t["text"] for t in state["team"]}
    claims.update({e["id"]: e.get("text", "") for e in state.get("events", [])})
    texts = [docs[r] for r in card.get("refs") or [] if r in docs]
    if card.get("team_link") in claims:
        texts.append(claims[card["team_link"]])
    return texts or ([x["text"] for x in state["sources"]]
                     + [t["text"] for t in state["team"]])


def ungrounded_numbers(card, state):
    """Tal i kortets textfält som inte finns i det underlag kortet hänvisar till."""
    texts = _referenced_texts(card, state)
    haystack = " ".join(texts)
    hay_low = haystack.lower()
    tokens = _number_tokens(haystack)
    missing = []
    for key, text in card.items():
        if key in {"refs", "team_link"} or not isinstance(text, str):
            continue
        # D16/T3/E2 är referenser, inte tal – ta bort dem före kontrollen.
        value = re.sub(r"\b[DET]\d+\b", " ", text)
        for number in _NUM_TOKEN.findall(value):
            forms = {number, number.replace(",", "."), number.replace(".", ",")}
            if not forms & tokens:
                missing.append(f"{key}: {number}")
        for word, unit in _WORD_UNIT.findall(value):
            digit = _word_value(word.lower())
            if digit is None:
                continue
            phrase = f"{word} {unit}".lower()
            if phrase not in hay_low and f"{digit} {unit}".lower() not in hay_low:
                missing.append(f"{key}: {word} {unit}")
    return missing


def checked_cards(data,state):
    cards=data.get("cards")
    fields=set(CARD_TEXT)|{"refs","team_link","konfidens","reversibel"}
    choices={"konfidens":{"låg","medel","hög"},"reversibel":{"ja","nej","delvis"}}
    documents={x["id"]:x["text"] for x in state["sources"]}
    reports={t["id"]:t["text"] for t in state["team"]}
    reports.update({x["id"]:x["text"] for x in state.get("events",[])})
    if not isinstance(cards,list) or len(cards)!=3:
        raise ValueError("Exakt tre kort krävs.")
    out=[]
    for c in cards:
        if set(c)!=fields or any(not isinstance(c[k],str) or not c[k].strip() for k in fields-{"refs","team_link"}):
            raise ValueError("Ofullständigt kort.")
        for key,allowed in choices.items():
            if c[key] not in allowed:
                raise ValueError(f"Ogiltigt värde i {key}: {c[key]!r}.")
        refs=c["refs"]
        if not isinstance(refs,list) or not refs or any(not isinstance(r,str) or r not in documents for r in refs):
            raise ValueError("Källfakta måste hämtas från låsta dokumentrader.")
        link=c["team_link"]
        if link is not None and (not isinstance(link,str) or link not in reports):
            raise ValueError("Okänd teamreferens.")
        missing=ungrounded_numbers(c,state)
        if missing:
            raise ValueError("Tal som inte går att härleda ur underlaget: "+", ".join(missing)+". Sätt inga egna siffergränser.")
        out.append({**c,"status":"hypotes, ej verifierad","quoted_document_lines":{r:documents[r] for r in refs},"team_report":reports.get(link)})
    return out

RULE_SV="""Granska produktkartan. Skriv tre korta, olika scenarier som hypoteser. Knyt varje scenario till dokumentrader i refs. T och E är teamuppgifter och får bara stå i team_link. Om events finns: använd minst en konkret teamföreslagen mekanism från propose och gör minst ett motprov av en motsägelse från dispute. Om en reservväg är motstridig, beskriv villkorat att den kanske saknas; hävda inte att den finns.

Bygg varje scenario som en bisociation: ställ två logiker mot varandra (t.ex. avsedd användning mot undantag, nytta för användaren mot kostnad för tredje part, nu mot skala, eller projektets förklaring mot en motsatt incitamentslogik) och visa var de möts. mekanism ska säga varför kedjan uppstår ur mötet. tid_nara och tid_lang vad som syns först respektive efter lång tid. direkt, indirekt, tredje_part och samhalle vem som drabbas i varje lager.

indikator och motbevis hör ihop: indikator är vad som kan observeras i verkligheten och skiljer logikerna åt; motbevis är vilket observerat utfall som skulle fälla scenariot. Utan den kopplingen är scenariot inte prövbart.

test ska ange A jämfört med B och vad som mäts. decision ska säga vilket observerat utfall som skulle få teamet att begränsa eller pausa. paradox ska ange vilket mått som förbättras medan skadan ökar – vilken skada som blir osynlig just för att måttet ser bra ut. kostnadsbarare ska namnge vilka som bär kostnaden och om de får nyttan. konfidens är låg, medel eller hög utifrån de bärande antagandena. reversibel är ja, nej eller delvis.

Sätt inte egna siffergränser eller sannolikheter. Hitta inte på resultat eller befintliga funktioner."""

RULE_EN="""Review the product map. Write three short, different scenarios as hypotheses. Tie each scenario to document lines in refs. T and E are team claims and may only appear in team_link. If events exist: use at least one concrete team-proposed mechanism from propose and make at least one counter-test of a contradiction from dispute. If a fallback is contradictory, describe conditionally that it may be missing; do not claim it exists.

Build each scenario as a bisociation: put two logics against each other (e.g. intended use against exception, benefit for the user against cost for a third party, now against scale, or the project's explanation against an opposing incentive logic) and show where they meet. mekanism says why the chain arises from the meeting. tid_nara and tid_lang what appears first and after a long time. direkt, indirekt, tredje_part and samhalle who is hit in each layer.

indikator and motbevis belong together: indikator is what can be observed in reality and tells the logics apart; motbevis is which observed outcome would falsify the scenario. Without that link the scenario cannot be tested.

test states A compared with B and what is measured. decision says which observed outcome would make the team limit or pause. paradox states which measure improves while harm grows – which harm becomes invisible precisely because the measure looks good. kostnadsbarare names who bears the cost and whether they get the benefit. konfidens is låg, medel or hög from the load-bearing assumptions. reversibel is ja, nej or delvis.

Do not set your own numeric thresholds or probabilities. Do not invent results or existing features."""
def cards(s):
    schema=copy.deepcopy(CARD_SCHEMA)
    props=schema["properties"]["cards"]["items"]["properties"]
    docs=[d["id"] for d in s["sources"]]
    # TEXT delas av alla textfält – ersätt objektet, mutera det aldrig.
    props["refs"]["items"]={**TEXT,"enum":docs}
    props["team_link"]["anyOf"][0]={**TEXT,"enum":[t["id"] for t in s["team"] if "replaced_by" not in t]+[e["id"] for e in s.get("events",[])]}
    prompt=tr(RULE_SV,RULE_EN)+tr("\nProduktkarta: ","\nProduct map: ")+json.dumps(s,ensure_ascii=False)
    prompt+=tr("\nTillgängliga dokumentrader (endast dessa får stå i refs): ",
               "\nAvailable document lines (only these may appear in refs): ")+"; ".join(f"{d['id']}: {d['text']}" for d in s["sources"])
    prompt+=tr(
        "\nFältguide: title=scenariots korta namn (text), assumption=vad som antas, effect=vad som händer och vem som drabbas, benefit=vem som får nyttan, test=A jämfört med B och vad som mäts, decision=vilket observerat utfall som får teamet att begränsa eller pausa, paradox=vilket mått som förbättras medan skadan ökar, kostnadsbarare=vilka som bär kostnaden och om de får nyttan, bikosiation=vilka två logiker som krockar och var de möts, mekanism=varför effekten uppstår, tid_nara=vad som syns först, tid_lang=vad som syns efter lång tid, direkt/indirekt/tredje_part/samhalle=vem drabbas i varje lager, indikator=vad som kan observeras i verkligheten, motbevis=vilket observerat utfall skulle fälla scenariot, konfidens=låg|medel|hög, reversibel=ja|nej|delvis, refs=[dokument-id], team_link=T/E-id eller null.",
        "\nField guide: title=short scenario name (text), assumption=what is assumed, effect=what happens and who is affected, benefit=who gets the benefit, test=A compared with B and what is measured, decision=which observed outcome makes the team limit or pause, paradox=which measure improves while harm grows, kostnadsbarare=who bears the cost and whether they get the benefit, bikosiation=which two logics collide and where they meet, mekanism=why the effect arises, tid_nara=what appears first, tid_lang=what appears after a long time, direkt/indirekt/tredje_part/samhalle=who is hit in each layer, indikator=what can be observed in reality, motbevis=which observed outcome would falsify the scenario, konfidens=låg|medel|hög, reversibel=ja|nej|delvis, refs=[document id], team_link=T/E id or null.")
    last=None
    for _ in range(2):
        if last:
            prompt=prompt+tr("\nFÖREGÅENDE SVAR UNDERKÄNDES: ","\nTHE PREVIOUS ANSWER WAS REJECTED: ")+last+tr(
                f". refs får ENDAST innehålla dokument-id ({', '.join(docs)}); T- och E-id hör endast i team_link. Skriv om meningen utan siffran om talet inte finns i underlaget.",
                f". refs may ONLY contain document ids ({', '.join(docs)}); T and E ids belong only in team_link. Rewrite the sentence without the number if it is not in the material.")
        try:
            return checked_cards(call(prompt,schema),s)
        except ValueError as e:
            last=str(e)
    raise ValueError(last)


def questions(s):
    prompt=tr("""Ställ exakt tre följdfrågor på svenska om just detta case, med verkliga sakord från underlaget. En fråga om en förbisedd grupp, en om hur reservvägen faktiskt fungerar i den aktuella versionen, en om vad som inte mäts. Fråga inte vad som redan står uttryckligen i dokumentet; fråga om det oklara eller saknade. Svara JSON med questions: en lista med topic och question per fråga.""",
              """Ask exactly three follow-up questions in English about this case, with real nouns from the material. One question about an overlooked group, one about how the fallback actually works in the current version, one about what is not measured. Do not ask what the document already states explicitly; ask about the unclear or missing. Answer JSON with questions: a list with topic and question per question.""")
    q=call(prompt+tr("\nProduktkarta: ","\nProduct map: ")+json.dumps(s,ensure_ascii=False),QUESTION_SCHEMA).get("questions",[])
    assert len(q)==3 and all(set(x)=={"topic","question"} and all(isinstance(v,str) and v.strip() for v in x.values()) for x in q)
    return q

PREMORTEM_SV="""Anta att projektet redan har misslyckats två år efter införandet. Skriv tre korta obduktioner som olika orsakskedjor: vad som gick fel steg för steg, vilka som drabbades (även indirekt), vilken tidig signal som hade kunnat upptäckas, och ett test som skulle ha fångat det. Utgå från produktkartan; hitta inte på nya produktfakta. Ange inga egna siffror."""
PREMORTEM_EN="""Assume the project has already failed two years after launch. Write three short post-mortems as different causal chains: what went wrong step by step, who was affected (also indirectly), which early signal could have been detected, and a test that would have caught it. Start from the product map; do not invent new product facts. Do not give your own numbers."""

def premortem(s):
    data = call(tr(PREMORTEM_SV,PREMORTEM_EN)+tr("\nProduktkarta: ","\nProduct map: ")+json.dumps(s,ensure_ascii=False),PREMORTEM_SCHEMA)
    obduktion = data.get("obduktion")
    fields = {"orsak", "drabbad", "tidig_signal", "test"}
    if not isinstance(obduktion, list) or len(obduktion) != 3:
        raise ValueError("Exakt tre obduktioner krävs.")
    for row in obduktion:
        if not isinstance(row, dict) or set(row) != fields:
            raise ValueError("Ofullständig obduktion.")
        if any(not isinstance(row[field], str) or not row[field].strip() for field in fields):
            raise ValueError("Ofullständig obduktion.")
        missing = ungrounded_numbers(row, s)
        if missing:
            raise ValueError("Tal som inte går att härleda ur underlaget: "+", ".join(missing)+".")
    return obduktion

def input_changes(before,q):
    f=sys.stderr
    print(json.dumps({"produktkarta":before,"följdfrågor":q},ensure_ascii=False,indent=2),file=f)
    print("Skriv ändringar som JSON-lista på en rad. Se DEMO.json för form. Tom rad = inga ändringar.",file=f)
    line=sys.stdin.readline().strip()
    return json.loads(line) if line else []

def main():
    global PROVIDER, MODEL, SUBQ_MODEL
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--interactive",action="store_true",help="Visa kartan och läs ändringar från stdin.")
    parser.add_argument("--manual-demo",action="store_true",help="Använd granskade exempel, inte språkmodellen.")
    parser.add_argument("--case",type=pathlib.Path,default=ROOT/"DEMO.json")
    parser.add_argument("--provider",choices=("ollama","subq"),default=PROVIDER)
    parser.add_argument("--model",help="Modellnamn (Ollama-tagg eller SubQ-modell).")
    a=parser.parse_args()
    PROVIDER=a.provider
    if a.model:
        MODEL=a.model
        SUBQ_MODEL=a.model
    base=json.loads(a.case.read_text())
    changes=base.pop("edits",[])
    for n,item in enumerate(base["team"],1): item.update(id=f"T{n}",evidence_status="teamuppgift")
    before=apply(base,[])
    if a.manual_demo:
        if a.case.resolve() != (ROOT/"DEMO.json").resolve(): parser.error("--manual-demo kräver det inbyggda demofallet.")
        canned=json.loads((ROOT/"MANUELL_DEMO.json").read_text())
        q=canned["questions"]
        initial=checked_cards({"cards":canned["before"]},before)
    else:
        q=questions(before)
        initial=cards(before)
    after=apply(base,input_changes(before,q) if a.interactive else changes)
    final=checked_cards({"cards":canned["after"]},after) if a.manual_demo else cards(after)
    obduktion=[] if a.manual_demo else premortem(after)
    return {"modell":None if a.manual_demo else MODEL,"generator":"handgranskade_demokort" if a.manual_demo else "lokal_modell","frågor":q,"karta_före":before,"kort_före":initial,"karta_efter":after,"kort_efter":final,"obduktion":obduktion,"råa_anrop":raw}

if __name__=="__main__":
    try:
        result=main()
    except (ValueError, AssertionError, OSError):
        print(json.dumps({"fel":"Körning blockerad; inget underlag exporterat.","råa_anrop":raw},ensure_ascii=False),file=sys.stderr)
        raise
    print(json.dumps(result,ensure_ascii=False,indent=2))
