
import json
import re

from llm import get_llm
from agents.prompts.orchestrator_prompt import ORCHESTRATOR_PROMPT


VALID_AGENTS = {"documents", "sql", "web"}


def select_agents(question, history=""):

    try:
        response = get_llm().invoke(
            ORCHESTRATOR_PROMPT.format(
                history=history,
                question=question
            )
        )

        match = re.search(r"\{.*\}", response.content, re.DOTALL)

        if not match:
            raise ValueError("Invalid JSON response.")

        data = json.loads(match.group(0))

        agents = list(dict.fromkeys(
            agent for agent in data.get("agents", [])
            if agent in VALID_AGENTS
        ))

        return {
            "agents": agents,
            "reason": data.get("reason", ""),
            "rewritten_query": data.get("rewritten_query", question),
            "error": None
        }

    except Exception as error:
        return {
            "agents": [],
            "reason": "",
            "rewritten_query": question,
            "error": str(error)
        }
