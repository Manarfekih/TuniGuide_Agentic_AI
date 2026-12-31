
from langgraph.graph import StateGraph, START, END

from graph.state import AgentState

from graph.agent_nodes import (
    orchestrator_node,
    documents_node,
    sql_node,
    web_node
)

from graph.quality_nodes import (
    synthesis_node,
    reflection_node
)

from graph.routing import (
    route_next,
    route_after_reflection
)


def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node("orchestrator", orchestrator_node)
    graph.add_node("documents", documents_node)
    graph.add_node("sql", sql_node)
    graph.add_node("web", web_node)
    graph.add_node("synthesize", synthesis_node)
    graph.add_node("reflect", reflection_node)

    graph.add_edge(START, "orchestrator")

    destinations = {
        "documents": "documents",
        "sql": "sql",
        "web": "web",
        "synthesize": "synthesize",
        END: END
    }

    graph.add_conditional_edges(
        "orchestrator",
        route_next,
        destinations
    )

    for agent in ("documents", "sql", "web"):
        graph.add_conditional_edges(
            agent,
            route_next,
            destinations
        )

    graph.add_edge("synthesize", "reflect")

    graph.add_conditional_edges(
        "reflect",
        route_after_reflection,
        {
            "orchestrator": "orchestrator",
            END: END
        }
    )

    return graph.compile()


agentic_graph = build_graph()


def ask_agentic_system(question, history=""):

    initial_state = {
        "question": question,
        "active_query": question,
        "history": history,
        "retry_count": 0,
        "retry_needed": False,
        "routing_error": "",
        "synthesis_error": "",
        "results": [],
        "trace": []
    }

    return agentic_graph.invoke(initial_state)
