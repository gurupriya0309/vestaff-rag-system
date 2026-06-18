from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Directories
DATA_DIR = BASE_DIR / "data"
VECTOR_STORE_DIR = BASE_DIR / "vector_store"
DATABASE_DIR = BASE_DIR / "database"

# Create directories if missing
VECTOR_STORE_DIR.mkdir(exist_ok=True)
DATABASE_DIR.mkdir(exist_ok=True)

# Files
PDF_PATH = DATA_DIR / "AWS_Customer_Agreement.pdf"

FAISS_INDEX_PATH = VECTOR_STORE_DIR / "faiss.index"
CHUNKS_PATH = VECTOR_STORE_DIR / "chunks.pkl"

SQLITE_DB_PATH = DATABASE_DIR / "rag_logs.db"

# Embedding Model
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Ollama Model
OLLAMA_MODEL = "mistral"

# Chunk Settings
CHUNK_SIZE = 250
CHUNK_OVERLAP = 50

# Retrieval Settings
TOP_K = 1