from pathlib import Path
import os
from dotenv import load_dotenv
load_dotenv()
ROOT = Path(__file__).resolve().parent.parent
DATA = Path(os.getenv("DATA_DIR", ROOT / "data"))
DATA.mkdir(parents=True, exist_ok=True)
(DATA / "documents").mkdir(exist_ok=True)
(DATA / "versions").mkdir(exist_ok=True)
OLLAMA = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
PRIMARY = os.getenv("PRIMARY_MODEL", "qwen3:8b")
LIGHT = os.getenv("LIGHT_MODEL", "qwen3:4b")
EMBED = os.getenv("EMBED_MODEL", "nomic-embed-text")
MAX_CONTEXT = int(os.getenv("MAX_CONTEXT_CHARS", "12000"))
DB = DATA / "evoagentx.sqlite3"
GRAPH = DATA / "knowledge_graph.json"
CONFIG = DATA / "active_config.json"
VERSIONS = DATA / "versions"
