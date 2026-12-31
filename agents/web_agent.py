
from agents.tools.web_tool import search_web


def run_web_agent(question):

    try:
        result = search_web(question)

        items = result.get("results", []) if isinstance(result, dict) else []

        sources = [
            {
                "type": "web",
                "title": item.get("title", "Web result"),
                "url": item.get("url", "")
            }
            for item in items
            if item.get("url")
        ]

        answer = "\n\n".join(
            f"{item.get('title')}: {item.get('content')}\n"
            f"URL: {item.get('url')}"
            for item in items
        )

        return {
            "agent": "web",
            "answer": answer,
            "results": items,
            "sources": sources,
            "sufficient": False,
            "error": None if items else "No web results."
        }

    except Exception as error:

        return {
            "agent": "web",
            "answer": "",
            "results": [],
            "sources": [],
            "sufficient": False,
            "error": str(error)
        }
