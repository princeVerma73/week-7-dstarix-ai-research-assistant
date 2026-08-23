import os
import json

from dotenv import load_dotenv
from langchain_core.tools import tool
from tavily import TavilyClient

load_dotenv()

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def research_topic(query: str) -> str:
    """Search the web for relevant information about a research topic."""

    response = tavily_client.search(
        query=query,
        search_depth="basic",
        max_results=5
    )

    results = response.get("results", [])

    if not results:
        return json.dumps([])

    structured_results = []

    for result in results:
        structured_results.append({
            "title": result.get("title", ""),
            "content": result.get("content", ""),
            "url": result.get("url", "")
        })

    return json.dumps(structured_results)