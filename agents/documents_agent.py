
from rag.generation import answer_question


def run_documents_agent(question):
    try:
        result = answer_question(question, k=4)

        sources = []
        for name, page in result.get("sources", []):
            sources.append({
                "type": "document",
                "source": f"{name}, page {page}"
            })

        return {
            "agent": "documents",
            "answer": result.get("answer", ""),
            "sources": sources,
            "sufficient": result.get("sufficient", False),
            "error": None
        }

    except Exception as error:
        return {
            "agent": "documents",
            "answer": "",
            "sources": [],
            "sufficient": False,
            "error": str(error)
        }
