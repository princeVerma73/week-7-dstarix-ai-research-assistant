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
    tool_results = []

    for message in state["messages"]:
        if getattr(message, "type", None) == "tool":
            tool_results.append(message.content)

    if not tool_results:
        return {
            "processed_information": "No research information was retrieved."
        }

    processed_information = "\n\n".join(tool_results)

    return {
        "processed_information": processed_information
    }

def summarize_node(state: ResearchState):
    prompt = f"""
You are an AI Research Assistant.

Generate a clear and concise research summary based ONLY on
the information retrieved by the research tool.

Retrieved information:
{state["processed_information"]}

Requirements:
- Give a clear answer to the user's question.
- Focus on the most relevant information.
- Remove unnecessary repetition.
- Do not invent facts that are not present in the retrieved information.
- Mention important sources when available.

User question:
{state["messages"][0].content}
"""

    response = llm.invoke(prompt)

    return {
        "final_summary": response.content
    }