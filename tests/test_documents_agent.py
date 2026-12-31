
from agents.documents_agent import run_documents_agent


def test_documents_agent_returns_answer_and_sources():
    question = "Tell me about the history of Djerba."

    result = run_documents_agent(question)

    assert result["agent"] == "documents"
    assert result["error"] is None
    assert result["answer"].strip() != ""
    assert result["sufficient"] is True

    assert result["sources"], "No document sources were returned."

    assert all(
        source["type"] == "document"
        for source in result["sources"]
    )

    assert all(
        source.get("source")
        for source in result["sources"]
    )
