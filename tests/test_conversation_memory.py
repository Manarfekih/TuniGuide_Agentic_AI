from graph.workflow import ask_agentic_system


def test_conversation_history_is_preserved():
    history = (
        "User: Tell me about Carthage.\n"
        "Assistant: Carthage is an ancient historical site in Tunisia."
    )

    question = "How many visitors did Carthage receive?"

    result = ask_agentic_system(
        question,
        history=history
    )

    assert result["history"] == history
    assert result["question"] == question
    assert result["answer"].strip() != ""