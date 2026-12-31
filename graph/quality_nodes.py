
import re
from datetime import date

from graph.state import AgentState
from graph.prompts import SYNTHESIS_PROMPT, REFLECTION_PROMPT
from llm import get_llm
from config import MAX_REFLECTION_RETRIES


def validate_web_evidence(answer, observations):
    web_results = [
        item
        for result in observations
        if result.get("agent") == "web"
        for item in result.get("results", [])
    ]

    if not web_results:
        return False

    source_text = " ".join(
        f"{item.get('title', '')} {item.get('content', '')}"
        for item in web_results
    ).lower()

    answer_years = set(re.findall(r"\b20\d{2}\b", answer))
    source_years = set(re.findall(r"\b20\d{2}\b", source_text))

    if not answer_years.issubset(source_years):
        return False

    event_names = re.findall(
        r"(?:\*\*|###\s*)([^*\n#]+)",
        answer
    )

    for name in event_names:
        name = name.strip()

        if len(name.split()) >= 2 and name.lower() not in source_text:
            return False

    return True


def synthesis_node(state: AgentState):
    observations = state.get("results", [])

    if not observations:
        return {
            "answer": "I could not find relevant information.",
            "synthesis_error": "",
            "trace": state.get("trace", []) + [
                "No agent observations available."
            ]
        }

    prompt = SYNTHESIS_PROMPT.format(
        history=state.get("history", ""),
        question=state["question"],
        observations=observations
    )

    try:
        response = get_llm(0.1).invoke(prompt)

        return {
            "answer": response.content.strip(),
            "synthesis_error": "",
            "trace": state.get("trace", []) + [
                "Synthesis completed."
            ]
        }

    except Exception as error:
        return {
            "answer": "Unable to generate the final answer.",
            "synthesis_error": str(error),
            "trace": state.get("trace", []) + [
                f"Synthesis failed: {error}"
            ]
        }


def has_outdated_events(question, answer):
    keywords = ["latest", "recent", "current", "newest"]

    if not any(word in question.lower() for word in keywords):
        return False

    years = [
        int(year)
        for year in re.findall(r"\b20\d{2}\b", answer)
    ]

    return bool(years) and max(years) < date.today().year


def reflection_node(state: AgentState):
    if state.get("synthesis_error") or not state.get("results"):
        return {
            "retry_needed": False,
            "reflection": "Reflection skipped.",
            "trace": state.get("trace", []) + [
                "Reflection skipped."
            ]
        }

    retry_count = state.get("retry_count", 0)

    prompt = REFLECTION_PROMPT.format(
        question=state["question"],
        answer=state.get("answer", ""),
        observations=state.get("results", []),
        current_date=date.today().isoformat()
    )

    try:
        response = get_llm().invoke(prompt)
        verdict = response.content.strip()

    except Exception:
        verdict = "RETRY: Verify the original question again."

    if has_outdated_events(
        state["question"],
        state.get("answer", "")
    ):
        verdict = (
            "RETRY: Search for recent events with confirmed dates "
            "and original sources."
        )

    web_was_used = any(
        result.get("agent") == "web"
        for result in state.get("results", [])
    )

    if web_was_used and not validate_web_evidence(
        state.get("answer", ""),
        state.get("results", [])
    ):
        verdict = (
            "RETRY: Search for sources that explicitly support "
            "the event names and dates."
        )

    retry_needed = verdict.upper().startswith("RETRY:")

    if verdict.upper() != "PASS" and not retry_needed:
        retry_needed = True
        verdict = "RETRY: Verify the answer using relevant sources."

    retry_needed = retry_needed and (
        retry_count < MAX_REFLECTION_RETRIES
    )

    update = {
        "retry_needed": retry_needed,
        "reflection": verdict,
        "trace": state.get("trace", []) + [
            f"Reflection: {verdict[:200]}"
        ]
    }

    if retry_needed:
        suggestion = verdict.split(":", 1)[1].strip()

        update["active_query"] = (
            f"{state['question']} "
            f"Additional verification: {suggestion}"
        )

        update["retry_count"] = retry_count + 1

    elif verdict.upper().startswith("RETRY:"):
        update["answer"] = (
            "I could not verify a reliable answer using "
            "the available sources. Please try again later."
        )

    return update
