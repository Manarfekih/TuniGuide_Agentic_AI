from agents.orchestrator import select_agents


def test_documents_and_sql_combination():
    question = "Explain Carthage history and show its visitor statistics."

    result = select_agents(question)

    assert result["error"] is None
    assert set(result["agents"]) == {"documents", "sql"}


def test_documents_and_web_combination():
    question = "Explain Djerba history and find its latest cultural events."

    result = select_agents(question)

    assert result["error"] is None
    assert set(result["agents"]) == {"documents", "web"}


def test_sql_and_web_combination():
    question = (
    "What was the number of visitors recorded for Carthage, "
    "and what upcoming events are scheduled in Tunisia?"
    )

    result = select_agents(question)

    assert result["error"] is None
    assert set(result["agents"]) == {"sql", "web"}


def test_all_three_agents_combination():
    question = (
        "Explain Djerba heritage, show its visitor statistics "
        "and find recent cultural events."
    )

    result = select_agents(question)

    assert result["error"] is None
    assert set(result["agents"]) == {"documents", "sql", "web"}