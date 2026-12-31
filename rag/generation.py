
import re
import requests

from .reranking import rerank_chunks
from .config import (
    RETRIEVAL_K,
    LLM_MODEL,
    OLLAMA_GENERATE_URL,
    MIN_SIMILARITY,
)
from .retrieval import retrieve
from .prompt_template import build_prompt


NO_INFO_MSG = (
    "I don't have enough information in the available documents "
    "to answer this question."
)

REFUSAL_MARKER = "[INSUFFICIENT_CONTEXT]"


def answer_question(question: str, k: int = RETRIEVAL_K) -> dict:
    retrieved_chunks = retrieve(question, k=k)

    if not retrieved_chunks or max(
        chunk["score"] for chunk in retrieved_chunks
    ) < MIN_SIMILARITY:
        return {
            "answer": NO_INFO_MSG,
            "retrieved_chunks": retrieved_chunks,
            "reranked_chunks": [],
            "chunks": [],
            "sources": [],
            "sufficient": False
        }

    reranked_chunks = rerank_chunks(question, retrieved_chunks)

    chunks = reranked_chunks

    context = "\n\n".join(
        f'Source: {c["source"]}, Page: {c["page"]}\n{c["text"]}'
        for c in chunks
    )

    prompt = build_prompt(context, question)

    response = requests.post(
        OLLAMA_GENERATE_URL,
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.1}
        },
        timeout=180
    )

    response.raise_for_status()
    answer = response.json()["response"].strip()

    if answer == REFUSAL_MARKER:
        return {
            "answer": NO_INFO_MSG,
            "retrieved_chunks": retrieved_chunks,
            "reranked_chunks": reranked_chunks,
            "chunks": chunks,
            "sources": [],
            "sufficient": False
        }
    answer = answer.replace(REFUSAL_MARKER, "").strip()

    match = re.search(
        r"\*\*Answer:\*\*\s*(.*)",
        answer,
        flags=re.IGNORECASE | re.DOTALL
    )

    if match:
        answer = match.group(1).strip()

    cited_sources = re.findall(
        r"([\w.-]+\.pdf).*?\bpage\s*:?\s*(\d+)",
        answer,
        flags=re.IGNORECASE
    )

    available_sources = {
        (chunk["source"], chunk["page"])
        for chunk in chunks
    }

    sources = sorted({
        (filename, int(page))
        for filename, page in cited_sources
        if (filename, int(page)) in available_sources
    })

    return {
    "answer": answer,
    "retrieved_chunks": retrieved_chunks,
    "reranked_chunks": reranked_chunks,
    "chunks": chunks,
    "sources": sources,
    "sufficient": True
}
