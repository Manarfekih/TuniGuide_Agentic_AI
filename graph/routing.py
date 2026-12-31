
from langgraph.graph import END

from graph.state import AgentState


def route_next(state: AgentState):

    if state.get("routing_error"):
        return END

    pending_agents = state.get("pending_agents", [])

    if pending_agents:
        return pending_agents[0]

    return "synthesize"


def route_after_reflection(state: AgentState):

    if state.get("synthesis_error"):
        return END

    if not state.get("results"):
        return END

    if state.get("retry_needed", False):
        return "orchestrator"

    return END
