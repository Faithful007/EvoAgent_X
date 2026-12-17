from fastapi import FastAPI, HTTPException
from .schemas import Ask,Ingest,Evolution
from .memory import init_db,add
from .knowledge_graph import ingest_entities,summary
from .workflow import ask
from .evolution import active,propose,promote,rollback
app=FastAPI(title="EvoAgent-X Research Prototype",version="0.1.0")
@app.on_event("startup")
def startup(): init_db(); active()
@app.get("/health")
def health(): return {"status":"ok","version":"0.1.0"}
@app.post("/ingest")
def ingest(req:Ingest):
    try:
        add(req.text,req.source,req.domain)
        return {"stored":True,"domain":req.domain,"candidate_entities":ingest_entities(req.text,req.source,req.domain)}
    except Exception as e: raise HTTPException(500,str(e))
@app.post("/ask")
def question(req:Ask):
    try: return ask(req.question,req.domain,req.force_complex)
    except Exception as e: raise HTTPException(502,f"LLM/workflow error: {e}")
@app.get("/graph/{domain}")
def graph(domain:str): return {"domain":domain,"entities":summary(domain)}
@app.get("/config")
def config(): return active()
@app.post("/evolution/propose")
def evolution_propose(req:Evolution): return {"candidate":propose(req.reason,req.proposed_instruction),"status":"candidate_only"}
@app.post("/evolution/evaluate")
def evolution_evaluate(req:Evolution): return promote(propose(req.reason,req.proposed_instruction),req.approve)
@app.post("/evolution/rollback/{version}")
def evolution_rollback(version:int):
    try: return rollback(version)
    except FileNotFoundError as e: raise HTTPException(404,str(e))
