from .config import RERANKER_MODEL, RERANK_TOP_K
from sentence_transformers import CrossEncoder


reranker = CrossEncoder(RERANKER_MODEL)


def rerank_chunks(question: str, chunks: list[dict]) -> list[dict]:
    if not chunks:
        return []

    pairs = [
        (question, chunk["text"])
        for chunk in chunks
    ]

    scores = reranker.predict(pairs)

    reranked_chunks = []

    for chunk, score in zip(chunks, scores):
        reranked_chunks.append({
            **chunk,
            "rerank_score": float(score)
        })

    reranked_chunks.sort(
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    return reranked_chunks[:RERANK_TOP_K]