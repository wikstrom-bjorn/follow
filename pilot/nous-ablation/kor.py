import ast
from dataclasses import dataclass, field, asdict
import hashlib, json, pathlib, re, sys, time, types, urllib.request, random
import logging

base=pathlib.Path(__file__).resolve().parent
src=pathlib.Path.home()/"projects/Nous/src/nouse/tools/bisociative_solver.py"
source=src.read_bytes()
code=ast.parse(source)
names={"Primitive","Suggestion","SolverResult","solve","_DECOMPOSE_PROMPT","_SYNTHESIZE_PROMPT"}
def wanted(n):
    return isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name in names or isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id in names
selected=[n for n in code.body if wanted(n)]
assert len(selected)==6
module=types.ModuleType("follow_nous_isolated")
sys.modules[module.__name__]=module
module.__dict__.update(dataclass=dataclass,field=field,json=json,_log=logging.getLogger("follow_test"))
exec(compile(ast.Module(body=selected,type_ignores=[]),str(src),"exec"),module.__dict__)

frozen=json.loads((base/"INDATA.json").read_text())
MODEL="nemotron-3-nano:4b"
calls=[]
def ask(prompt, tokens=1400):
    config={"model":MODEL,"stream":False,"think":False,"format":"json","options":{"temperature":0,"seed":42,"num_predict":tokens},"messages":[{"role":"user","content":prompt}]}
    t=time.monotonic()
    req=urllib.request.Request("http://127.0.0.1:11434/api/chat",data=json.dumps(config).encode(),headers={"Content-Type":"application/json"})
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req,timeout=150) as resp:
        ans=json.load(resp)
    raw=ans["message"]["content"]
    calls.append({"sek":round(time.monotonic()-t,2),"done_reason":ans.get("done_reason"),"text":raw})
    assert ans.get("done_reason")=="stop",ans.get("done_reason")
    return json.loads(raw)
def terms(text):
    return set(re.findall(r"[\w]+",text.lower()))
def grams(tokens):
    return {t[i:i+3] for t in tokens if len(t)>=4 for i in range(len(t)-2)}
def search(q, top_k=10):
    words={w for w in terms(q) if len(w)>=4}
    parts=grams(words)
    candidates=[]
    for ident,dom,phrase,keywords in frozen["syntetiskt_bibliotek"]:
        tokens=terms(keywords+" "+phrase+" "+dom)
        score=5*len(words & tokens)+len(parts & grams(tokens))
        candidates.append({"id":ident,"domain":dom,"name":ident+": "+phrase,"score":score})
    ranked=sorted(candidates,key=lambda x:(-x["score"],x["id"]))
    hits=[r for r in ranked if r["score"]>=2]
    # Nullträff: gör materialet synligt som osorterad inspiration, inte som en sökträff.
    if not hits and top_k==5:
        return [{**r,"name":"Reservbibliotek (ingen sökträff), "+r["name"]} for r in ranked[:5]]
    return hits[:min(top_k,3)]
def no_write(*_):
    raise AssertionError("Ingest får aldrig ske i Follow-provet.")
module._llm_call=ask
module._search_nouse=search
module._ingest_knowledge=no_write
mode={
"A":"Gör en vanlig scenariogranskning av produktändringen.",
"B":"Följ kedjan ändring → påverkat antagande → scenariomekanism → test → beslut. Prioritera tre olika mekanismer. Leta också efter följder av att huvudmåttet förbättras, arbete eller risk som flyttas, och effekter på berörda som inte själva använder tjänsten.",
"C":"Följ kedjan ändring → påverkat antagande → scenariomekanism → test → beslut. Prioritera tre olika mekanismer. Leta också efter följder av att huvudmåttet förbättras, arbete eller risk som flyttas, och effekter på berörda som inte själva använder tjänsten."
}
shared="""Ge exakt tre scenarier på svenska. Behandla allt som hypotes, hitta inte på produktfakta. Svara som JSON med nyckeln scenarios, en lista av tre objekt med korta strängfält: title, assumption, mechanism (vad händer, vem drabbas och varför), test (praktiskt motprov med jämförelse och mätvärde), changes_decision (vilket utfall skulle ändra vilket beslut). Högst 100 ord per scenario. Använd inte metodnamn."""
out=[]
order=[(c,m) for c in frozen["case"] for m in "ABC"]
random.Random(42).shuffle(order)
for ix,(c,m) in enumerate(order,1):
    case=json.dumps(c,ensure_ascii=False)
    calls.clear()
    record={"case":c["id"],"method":m,"packet":f"P{ix:02d}"}
    extra=""
    if m=="C":
        adapted=module.solve("Hitta tidigare förbisedda konsekvenser och testbara analogier för följande produktändring: "+case,context="Granskning av syntetiskt produktcase; generera hypoteser, inte fakta.",feedback=False)
        assert adapted.primitives and adapted.suggestions and any(p.graph_hits for p in adapted.primitives), "Tomt eller ogrundat Nous-resultat"
        record["nous"]=asdict(adapted)
        hints=[{k:getattr(x,k) for k in ("source_domain","concept","application","implementation")} for x in adapted.suggestions[:3]]
        extra="\nValfria analogier som hypoteser, inte evidens: "+json.dumps(hints,ensure_ascii=False)
    prompt=shared+"\n"+mode[m]+"\nProduktfall: "+case+extra
    result=ask(prompt)
    fields={"title","assumption","mechanism","test","changes_decision"}
    scenarios=result["scenarios"]
    assert isinstance(scenarios,list) and len(scenarios)==3 and all(set(s)==fields and all(isinstance(v,str) and v.strip() for v in s.values()) for s in scenarios)
    record.update(scenarios=scenarios,calls=list(calls),final_prompt=prompt)
    out.append(record)
    print("Klart paket", record["packet"], flush=True)
d={"model":MODEL,"nous_source_sha256":hashlib.sha256(source).hexdigest(),"results":out}
with (base/"KORNING.json").open("x") as f: json.dump(d,f,ensure_ascii=False,indent=2)
with (base/"GRANSKNING_UTAN_ETIKETT.json").open("x") as f: json.dump([{k:r[k] for k in ("case","packet","scenarios")} for r in out],f,ensure_ascii=False,indent=2)
