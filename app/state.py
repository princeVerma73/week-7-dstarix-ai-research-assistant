from typing import Annotated
from typing_extensions import TypedDict

from langgraph.graph.message import add_messages


class ResearchState(TypedDict):
    messages: Annotated[list, add_messages]
    search_query: str
    research_results: list[dict]
    processed_information: str
    final_summary: str