# EvoAgent-X runnable prototype v0.1

A bounded implementation of the uploaded research framework. It is not safety-certified.

## Implemented modules
- Perception/API: FastAPI ingestion and question endpoints.
- Continual memory: SQLite episodic records; optional Ollama embeddings and cosine retrieval; keyword fallback.
- Knowledge graph: NetworkX nodes/edges with domain and source provenance. Current entity extraction is a transparent heuristic baseline, not a validated ontology extractor.
- Multi-agent workflow: LangGraph research -> planning -> reasoning -> verification.
- Trust/governance: deterministic evidence/policy checks and explicit human approval for config promotion.
- Resource optimisation: lightweight/primary model routing using transparent heuristics.
- Evolution controller: bounded instruction candidates, versioning and rollback. No arbitrary code modification.

## Setup
Requires Python 3.11+ and Ollama. From this directory:

### PowerShell
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

### Git Bash
```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

Start Ollama, then pull defaults:
```bash
ollama serve
ollama pull qwen3:8b
ollama pull qwen3:4b
ollama pull nomic-embed-text
```
Set smaller installed model names in `.env` if hardware requires. Embeddings are optional; keyword retrieval remains available.

Run API:
```bash
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs.

## First run
POST `/ingest`:
```json
{"text":"Lithium-ion battery thermal runaway can involve heat generation and gas release. Assessment should distinguish evidence from assumptions.","source":"seed-note-001","domain":"engineering_safety"}
```
POST `/ask`:
```json
{"question":"What hazards may be associated with lithium-ion battery thermal runaway?","domain":"engineering_safety"}
```
Run `pytest -q`.

## Controlled evolution
1. POST `/evolution/propose` to create a candidate instruction.
2. Inspect it.
3. POST `/evolution/evaluate` with `approve:false`.
4. Review benchmark evidence and candidate.
5. Only after review, repeat with `approve:true`.
6. Roll back using `/evolution/rollback/{version}`.

The current candidate gate is only a static placeholder. Replace it with a frozen regression, security and evidence benchmark before research claims.

## Research limitations / next work
Improve entity and relation extraction, ontology constraints, contradiction detection, temporal facts, claim-level evidence verification, prompt-injection tests, agent topology adaptation, energy instrumentation and long-horizon continual-learning experiments. Do not use this prototype alone for consequential engineering decisions.
