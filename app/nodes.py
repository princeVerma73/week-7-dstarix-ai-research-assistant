import json

from app.state import ResearchState
from llm.model import llm
from tools.research_tools import research_topic


tools = [research_topic]

llm_with_tools = llm.bind_tools(tools)


def query_rewriter_node(state: ResearchState):
    user_question = ""

    for message in reversed(state["messages"]):
        if getattr(message, "type", None) == "human":
            user_question = message.content
            break

    prompt = f"""
You are a search query optimizer for an AI Research Assistant.

Convert the user's latest question into a clear and specific
web search query.

User's latest question:
{user_question}

Rules:
- Keep the original meaning.
- Use previous conversation context when helpful.
- Add useful keywords when necessary.
- Make the query specific.
- Return ONLY the optimized search query.
- Do not provide an answer.
"""

    try:
        response = llm.invoke(prompt)

        return {
            "search_query": response.content.strip()
        }

    except Exception:
        # If query rewriting fails, use the user's original question
        return {
            "search_query": user_question
        }


def agent_node(state: ResearchState):
    search_query = state.get("search_query", "")

    system_message = f"""
You are an AI Research Assistant.

Use the research_topic tool when web research is required.

The optimized search query prepared for research is:

{search_query}

When using the research tool, use this optimized query.
"""

    messages = [
        {
            "role": "system",
            "content": system_message
        }
    ] + state["messages"]

    try:
        response = llm_with_tools.invoke(messages)

        return {
            "messages": [response]
        }

    except Exception:
        return {
            "messages": []
        }


def process_research_node(state: ResearchState):
    research_results = []

    for message in state["messages"]:
        if getattr(message, "type", None) == "tool":

            try:
                results = json.loads(message.content)

                # Handle errors returned by the research tool
                if isinstance(results, dict) and "error" in results:
                    return {
                        "research_results": [],
                        "processed_information": results["error"]
                    }

                if isinstance(results, list):
                    research_results.extend(results)

            except json.JSONDecodeError:
                continue

    if not research_results:
        return {
            "research_results": [],
            "processed_information": (
                "No useful research information was retrieved."
            )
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
    latest_question = ""

    for message in reversed(state["messages"]):
        if getattr(message, "type", None) == "human":
            latest_question = message.content
            break

    processed_information = state.get(
        "processed_information",
        ""
    )

    prompt = f"""
You are an AI Research Assistant.

Answer the user's latest question using the conversation
context and available research information.

Latest user question:
{latest_question}

Available research information:
{processed_information}

Instructions:
- Understand references such as "it", "its", "they", etc.
  using the previous conversation.
- If relevant research information is available, use it.
- Do not invent facts.
- Give a clear and concise answer.
- Do not unnecessarily repeat the previous answer.
"""

    try:
        response = llm.invoke(prompt)

        return {
            "final_summary": response.content
        }

    except Exception:
        return {
            "final_summary": (
                "Sorry, I was unable to generate the research summary."
            )
        }