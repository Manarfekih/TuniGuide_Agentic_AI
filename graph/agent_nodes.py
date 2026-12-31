
from graph.state import AgentState
from agents.orchestrator import select_agents

from agents.documents_agent import run_documents_agent
from agents.sql_agent import run_sql_agent
from agents.web_agent import run_web_agent


AGENT_FUNCTIONS = {
    "documents": run_documents_agent,
    "sql": run_sql_agent,
    "web": run_web_agent
}


# Orchestrator node

def orchestrator_node(state: AgentState):
    query = state.get("active_query") or state["question"]

    decision = select_agents(
        query,
        state.get("history", "")
    )

    if decision.get("error"):
        return {
            "routing_error": decision["error"],
            "selected_agents": [],
            "pending_agents": [],
            "results": [],
            "answer": (
                "I could not determine which agents are needed. "
                "Please try again."
            ),
            "trace": state.get("trace", []) + [
                f"Orchestrator error: {decision['error']}"
            ]
        }

    agents = decision["agents"]

    return {
        "routing_error": "",
        "active_query": decision.get("rewritten_query") or query,
        "selected_agents": agents,
        "pending_agents": agents,
        "results": [],
        "trace": state.get("trace", []) + [
            f"Orchestrator selected {agents}: {decision['reason']}"
        ]
    }



def execute_agent(state: AgentState, agent_name: str):
    query = state.get("active_query") or state["question"]

    result = AGENT_FUNCTIONS[agent_name](query)

    pending = list(state.get("pending_agents", []))

    if pending and pending[0] == agent_name:
        pending.pop(0)

    status = result.get("error") or "completed"

    return {
        "results": state.get("results", []) + [result],
        "pending_agents": pending,
        "trace": state.get("trace", []) + [
            f"{agent_name.title()} Agent: {status}"
        ]
    }


def documents_node(state: AgentState):
    return execute_agent(state, "documents")


def sql_node(state: AgentState):
    return execute_agent(state, "sql")


def web_node(state: AgentState):
    return execute_agent(state, "web")
