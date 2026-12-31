
from .config import RETRIEVAL_K
from .embeddings import embed_query
from .vector_store import get_collection


def retrieve(question: str, k: int = RETRIEVAL_K) -> list[dict]:
    collection = get_collection()

    if collection.count() == 0:
        return []

    query_vector = embed_query(question)

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=k,
        include=["documents", "metadatas", "distances"]
    )

    chunks = []

    for chunk_id, text, metadata, distance in zip(
        results["ids"][0],
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    ):
        chunks.append({
            "id": chunk_id,
            "text": text,
            "source": metadata["source"],
            "page": metadata["page"],
            "score": round(1 - distance, 4)
        })

    return chunks
