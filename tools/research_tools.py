from langchain_core.tools import tool

@tool
def research_topic(query: str) -> str:
    """Research a topic and return relevant information."""

    return f"Research information collected for: {query}"