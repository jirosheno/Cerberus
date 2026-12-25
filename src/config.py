import os
from dotenv import load_dotenv
load_dotenv()

EMBED_MODEL = os.getenv("EMBED_MODEL", "BAAI/bge-small-en-v1.5")
RERANK_MODEL = os.getenv("RERANK_MODEL", "BAAI/bge-reranker-base")
DB_PATH = "data/cerberus.db"
CHROMA_PATH = "chroma_db"
PDF_DIR = "data/pdfs"
CACHE_DIR = "data/cache"
