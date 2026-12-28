from sentence_transformers import CrossEncoder
from src.config import RERANK_MODEL

_model = None

def rerank(query: str, chunks: list[dict], top_n: int = 4) -> list[dict]:
    """Score each (query, chunk) pair with a cross-encoder and keep the best top_n."""
    global _model
    if _model is None:
        _model = CrossEncoder(RERANK_MODEL)
    scores = _model.predict([(query, c["text"]) for c in chunks])
    ranked = sorted(zip(chunks, scores), key=lambda x: x[1], reverse=True)
    return [{**c, "rerank_score": round(float(s), 3)} for c, s in ranked[:top_n]]