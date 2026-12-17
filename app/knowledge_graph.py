import json, re, networkx as nx
from .config import GRAPH
def load():
    if GRAPH.exists():
        try: return nx.node_link_graph(json.loads(GRAPH.read_text(encoding="utf-8")))
        except Exception: pass
    return nx.DiGraph()
def save(g):
    GRAPH.write_text(json.dumps(nx.node_link_data(g),ensure_ascii=False,indent=2),encoding="utf-8")
def ingest_entities(text, source, domain):
    # Transparent baseline only: capitalised phrase candidates + co-mention edges.
    g=load()
    entities=list(dict.fromkeys(re.findall(r"\b[A-Z][A-Za-z0-9-]{2,}(?:\s+[A-Z][A-Za-z0-9-]{2,}){0,2}\b",text)))
    for e in entities: g.add_node(e,domain=domain,source=source,kind="candidate_entity")
    for a,b in zip(entities,entities[1:]): g.add_edge(a,b,relation="co-mentioned",domain=domain,source=source)
    save(g); return entities
def summary(domain):
    return [{"entity":n,**d} for n,d in load().nodes(data=True) if d.get("domain")==domain][:100]
