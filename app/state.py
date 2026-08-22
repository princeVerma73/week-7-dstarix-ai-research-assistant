from typing import TypedDict

class ResearchState(TypedDict, total=False):
    user_query: str
    research_results: list[str]
    processed_information: str
    final_summary: str