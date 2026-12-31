from agents.web_agent import run_web_agent


def test_web_agent_returns_search_results_and_sources():
    question = "What are the latest cultural events in Djerba?"

    result = run_web_agent(question)

    assert result["agent"] == "web"
    assert result["error"] is None
    assert result["results"]
    assert result["sources"]

    assert all(
        source["type"] == "web"
        for source in result["sources"]
    )

    assert all(
        source.get("url")
        for source in result["sources"]
    )