from typing import TypedDict, Any


class AgentState(TypedDict, total=False):
    question: str
    active_query: str
    history: str

    selected_agents: list[str]
    pending_agents: list[str]

    results: list[dict[str, Any]]
    trace: list[str]

    answer: str
    reflection: str
    synthesis_error: str

    retry_count: int
    retry_needed: bool

    routing_error: str