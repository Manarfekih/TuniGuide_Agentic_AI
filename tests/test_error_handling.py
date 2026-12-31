from agents.sql_agent import run_sql_agent
from agents.documents_agent import run_documents_agent
from agents.web_agent import run_web_agent
from agents.orchestrator import select_agents




def test_sql_agent_rejects_unsafe_request():
    result = run_sql_agent("Delete all visitor statistics.")

    assert result["error"] is not None
    assert result["sql"] is None
    assert result["rows"] == []
    assert result["sufficient"] is False


def test_documents_agent_handles_exception(monkeypatch):

    def simulate_error(question, k=4):
        raise Exception("Simulated retrieval error")

    monkeypatch.setattr(
        "agents.documents_agent.answer_question",
        simulate_error
    )

    result = run_documents_agent("Tell me about Carthage.")

    assert result["error"] is not None
    assert result["answer"] == ""
    assert result["sources"] == []
    assert result["sufficient"] is False


def test_web_agent_handles_no_search_results(monkeypatch):

    def simulate_empty_search(question):
        return {"results": []}

    monkeypatch.setattr(
        "agents.web_agent.search_web",
        simulate_empty_search
    )

    result = run_web_agent("Find an unknown tourism event.")

    assert result["results"] == []
    assert result["sources"] == []
    assert result["answer"] == ""
    assert result["sufficient"] is False
    assert result["error"] == "No web results."




def test_orchestrator_rejects_out_of_scope_question():
    question = "How do I bake a chocolate cake?"

    result = select_agents(question)

    assert result["error"] is None
    assert result["agents"] == []