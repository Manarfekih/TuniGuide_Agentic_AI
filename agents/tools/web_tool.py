
import os
from datetime import date

from langchain_tavily import TavilySearch
from config import WEB_MAX_RESULTS


def search_web(question):

    if not os.getenv("TAVILY_API_KEY"):
        raise ValueError("TAVILY_API_KEY is missing from .env.")

    current_year = date.today().year

    search_query = (
        f"{question} "
        f"events in {current_year}, upcoming events, "
        "confirmed dates, official announcements, "
        "organizer websites"
    )

    search_tool = TavilySearch(
        max_results=WEB_MAX_RESULTS,
        topic="general"
    )

    return search_tool.invoke({"query": search_query})
