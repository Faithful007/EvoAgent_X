import requests
from .config import OLLAMA, PRIMARY, LIGHT, EMBED
class Ollama:
    def generate(self, prompt, model=PRIMARY, system=""):
        r = requests.post(f"{OLLAMA}/api/generate", json={
            "model": model, "prompt": prompt, "system": system,
            "stream": False, "options": {"temperature": 0.2}}, timeout=180)
        r.raise_for_status()
        return r.json().get("response", "").strip()
    def embed(self, text):
        r = requests.post(f"{OLLAMA}/api/embed",
            json={"model": EMBED, "input": text}, timeout=60)
        r.raise_for_status()
        vectors = r.json().get("embeddings", [])
        return vectors[0] if vectors else None
    def route(self, question, force_complex=False):
        terms = ("compare", "derive", "optimise", "optimize", "uncertainty",
                 "multi-step", "risk", "evaluate", "design")
        complex_task = force_complex or len(question) > 700 or any(t in question.lower() for t in terms)
        return PRIMARY if complex_task else LIGHT
llm = Ollama()
