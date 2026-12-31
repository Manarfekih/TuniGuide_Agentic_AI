
from agents.sql_agent import run_sql_agent


def test_sql_agent_returns_answer_rows_and_source():
    question = "How many visitors did Carthage receive?"

    result = run_sql_agent(question)

    assert result["agent"] == "sql"
    assert result["error"] is None
    assert result["sufficient"] is True
    assert result["rows"]
    assert result["sql"] is not None
    assert result["sources"]

    assert any(
        source["type"] == "database"
        for source in result["sources"]
    )
