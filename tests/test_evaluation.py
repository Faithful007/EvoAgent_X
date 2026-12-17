from app.evaluation import evaluate,candidate_gate
def test_empty_answer_fails(): assert not evaluate("","Evidence "*40).passed
def test_evidence_gate(): assert not evaluate("Answer","").passed
def test_candidate_instruction_required(): assert not candidate_gate({"instruction":""})[0]
