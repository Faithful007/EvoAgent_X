import sqlite3, json
from datetime import datetime, timezone
import numpy as np
from .config import DB
from .llm import llm
def con():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c
def init_db():
    with con() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS memories(
        id INTEGER PRIMARY KEY, domain TEXT, source TEXT, content TEXT,
        embedding TEXT, created_at TEXT)""")
        c.execute("""CREATE TABLE IF NOT EXISTS runs(
        id INTEGER PRIMARY KEY, question TEXT, answer TEXT, domain TEXT,
        model TEXT, passed INTEGER, created_at TEXT)""")
def add(text, source, domain):
    vec = None
    try: vec = llm.embed(text)
    except Exception: pass
    with con() as c:
        c.execute("INSERT INTO memories(domain,source,content,embedding,created_at) VALUES(?,?,?,?,?)",
          (domain, source, text, json.dumps(vec) if vec else None, datetime.now(timezone.utc).isoformat()))
def search(query, domain, limit=5):
    rows = con().execute("SELECT * FROM memories WHERE domain=? ORDER BY id DESC LIMIT 500",(domain,)).fetchall()
    if not rows: return []
    qv = None
    try: qv = np.asarray(llm.embed(query))
    except Exception: pass
    scored=[]
    for row in rows:
        score=0.0
        if qv is not None and row["embedding"]:
            try:
                v=np.asarray(json.loads(row["embedding"])); den=np.linalg.norm(qv)*np.linalg.norm(v)
                score=float(np.dot(qv,v)/den) if den else 0
            except Exception: pass
        if score == 0:
            terms=set(query.lower().split()); words=set(row["content"].lower().split())
            score=len(terms & words)/max(1,len(terms))
        scored.append((score,dict(row)))
    return [x[1] for x in sorted(scored,key=lambda x:x[0],reverse=True)[:limit] if x[0]>0]
def log(question, answer, domain, model, passed):
    with con() as c:
        c.execute("INSERT INTO runs(question,answer,domain,model,passed,created_at) VALUES(?,?,?,?,?,?)",
          (question,answer,domain,model,int(passed),datetime.now(timezone.utc).isoformat()))
def run_history(limit=50):
    return [dict(x) for x in con().execute("SELECT * FROM runs ORDER BY id DESC LIMIT ?",(limit,)).fetchall()]
