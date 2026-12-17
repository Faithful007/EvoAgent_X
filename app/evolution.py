import json
from datetime import datetime, timezone
from .config import CONFIG,VERSIONS
from .evaluation import candidate_gate
DEFAULT={"version":1,"instruction":"Use retrieved evidence, distinguish facts from uncertainty, and state when sources are insufficient.","agent_roles":["research","planning","reasoning","execution","verification"],"model_policy":"complexity_router_v1"}
def active():
    if CONFIG.exists(): return json.loads(CONFIG.read_text(encoding="utf-8"))
    CONFIG.write_text(json.dumps(DEFAULT,indent=2),encoding="utf-8"); return DEFAULT.copy()
def propose(reason,instruction=None):
    old=active(); new=dict(old); new["version"]=old["version"]+1
    new["instruction"]=instruction or old["instruction"]
    new["reason"]=reason; new["created_at"]=datetime.now(timezone.utc).isoformat()
    return new
def promote(candidate,approve):
    ok,reasons=candidate_gate(candidate)
    if not ok: return {"promoted":False,"reasons":reasons}
    if not approve: return {"promoted":False,"requires_human_approval":True,"reasons":reasons}
    path=VERSIONS/f"config_v{candidate['version']}.json"
    path.write_text(json.dumps(candidate,indent=2),encoding="utf-8")
    CONFIG.write_text(json.dumps(candidate,indent=2),encoding="utf-8")
    return {"promoted":True,"version":candidate["version"],"reasons":reasons}
def rollback(version):
    p=VERSIONS/f"config_v{version}.json"
    if not p.exists(): raise FileNotFoundError(f"Version {version} not found")
    CONFIG.write_text(p.read_text(encoding="utf-8"),encoding="utf-8")
    return active()
