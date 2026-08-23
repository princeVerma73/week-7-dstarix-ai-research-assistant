import json

from app.state import ResearchState
from llm.model import llm
from tools.research_tools import research_topic


tools = [research_topic]

llm_with_tools = llm.bind_tools(tools)


def agent_node(state: ResearchState):
    response = llm_with_tools.invoke(state["messages"])

    return {
        "messages": [response]
    }


def process_research_node(state: ResearchState):
    research_results = []

    for message in state["messages"]:
        if getattr(message, "type", None) == "tool":
            try:
                results = json.loads(message.content)

                if isinstance(results, list):
                    research_results.extend(results)

            except json.JSONDecodeError:
                continue

    if not research_results:
        return {
            "research_results": [],
            "processed_information": "No useful research information was retrieved."
        }

    processed_parts = []

    for index, result in enumerate(research_results, start=1):
        title = result.get("title", "")
        content = result.get("content", "")
        url = result.get("url", "")

        processed_parts.append(
            f"Source {index}\n"
            f"Title: {title}\n"
            f"Content: {content}\n"
            f"URL: {url}"
        )

    processed_information = "\n\n".join(processed_parts)

    return {
        "research_results": research_results,
        "processed_information": processed_information
    }


def summarize_node(state: ResearchState):
    prompt = f"""
You are an AI Research Assistant.

Answer the user's question using ONLY the retrieved research
information below.

User question:
{state["messages"][0].content}

Retrieved research:
{state["processed_information"]}

Instructions:
- Give a clear and concise summary.
- Focus on information relevant to the question.
- Do not invent facts.
- Avoid unnecessary repetition.
- Use the retrieved sources as evidence.
"""

    response = llm.invoke(prompt)

    return {
        "final_summary": response.content
    }