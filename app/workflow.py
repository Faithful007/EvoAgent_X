from typing import TypedDict
from langgraph.graph import StateGraph, END
from .llm import llm
from .memory import search, log
from .knowledge_graph import summary
from .evolution import active
from .evaluation import evaluate
from .config import MAX_CONTEXT
class State(TypedDict,total=False):
    question:str; domain:str; model:str; force_complex:bool
    evidence:str; plan:str; draft:str; answer:str; evaluation:dict
def research(s):
    docs=search(s["question"],s["domain"],5); entities=summary(s["domain"])
    parts=[f"[Source: {d['source']}] {d['content']}" for d in docs]
    if entities: parts.append("Candidate graph entities: "+", ".join(x["entity"] for x in entities[:25]))
    return {"evidence":"\n\n".join(parts)[:MAX_CONTEXT]}
def planning(s):
    prompt=f"Make a short task plan; do not answer yet. Question: {s['question']} Evidence found: {bool(s.get('evidence'))}"
    return {"plan":llm.generate(prompt,model=s["model"])}
def reasoning(s):
    cfg=active()
    prompt=f"""Instruction: {cfg['instruction']}
Question: {s['question']}
Plan: {s.get('plan','')}
Retrieved evidence:
{s.get('evidence','No evidence retrieved.')}
Answer usefully and concisely. Cite source labels when present. If evidence is insufficient, say so.
Do not invent citations or claim independent verification."""
    return {"draft":llm.generate(prompt,model=s["model"])}
def verification(s):
    result=evaluate(s.get("draft",""),s.get("evidence",""))
    answer=s.get("draft","")
    if not result.passed: answer += "\n\nLimitations: "+"; ".join(result.reasons)
    log(s["question"],answer,s["domain"],s["model"],result.passed)
    return {"answer":answer,"evaluation":{"passed":result.passed,"evidence_present":result.evidence_present,"reasons":result.reasons}}
g=StateGraph(State)
for name,fn in [("research",research),("planning",planning),("reasoning",reasoning),("verification",verification)]: g.add_node(name,fn)
g.set_entry_point("research"); g.add_edge("research","planning"); g.add_edge("planning","reasoning"); g.add_edge("reasoning","verification"); g.add_edge("verification",END)
workflow=g.compile()
def ask(question,domain="engineering_safety",force_complex=False):
    model=llm.route(question,force_complex)
    out=workflow.invoke({"question":question,"domain":domain,"model":model,"force_complex":force_complex})
    return {"answer":out["answer"],"model":model,"evaluation":out["evaluation"],"evidence":out.get("evidence","")}
