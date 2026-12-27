import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from src.pipeline import ask

app = FastAPI(title="CERBERUS")

class Q(BaseModel):
    query: str
    prompt_config: str = "structured"

@app.post("/api/ask")
def api_ask(q: Q):
    return ask(q.query, q.prompt_config)

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")