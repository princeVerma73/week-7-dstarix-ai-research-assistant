from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from app.state import ResearchState
from app.nodes import agent_node
from tools.research_tools import research_topic

tools = [research_topic]

tool_node = ToolNode(tools)

builder = StateGraph(ResearchState)

builder.add_node("agent", agent_node)
builder.add_node("tools", tool_node)

builder.add_edge(START, "agent")

builder.add_conditional_edges(
    "agent",
    tools_condition,
    {
        "tools": "tools",
        END: END,
    },
)

builder.add_edge("tools", "agent")
graph = builder.compile()