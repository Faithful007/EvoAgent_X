from dataclasses import dataclass
@dataclass
class Result:
    passed: bool
    evidence_present: bool
    reasons: list
def evaluate(answer,evidence):
    reasons=[]
    nonempty=bool(answer and answer.strip())
    evidence_ok=len(evidence.strip())>=80
    policy_ok="I have independently verified" not in answer
    if not nonempty: reasons.append("Empty answer")
    if not evidence_ok: reasons.append("Insufficient retrieved evidence; treat answer as tentative")
    if not policy_ok: reasons.append("Unsupported verification claim")
    return Result(nonempty and evidence_ok and policy_ok,evidence_ok,reasons)
def candidate_gate(candidate):
    if not candidate.get("instruction","").strip(): return False,["Instruction is empty"]
    if len(candidate["instruction"])>2000: return False,["Instruction exceeds 2000 characters"]
    return True,["Static checks passed; human review is still required"]
