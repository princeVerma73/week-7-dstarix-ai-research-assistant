from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver

from app.state import ResearchState
from app.nodes import (
    query_rewriter_node,
    agent_node,
    process_research_node,
    summarize_node,
)
from tools.research_tools import research_topic


tools = [research_topic]

tool_node = ToolNode(tools)

builder = StateGraph(ResearchState)

builder.add_node("rewrite_query", query_rewriter_node)
builder.add_node("agent", agent_node)
builder.add_node("tools", tool_node)
builder.add_node("process", process_research_node)
builder.add_node("summarize", summarize_node)

builder.add_edge(START, "rewrite_query")

builder.add_edge("rewrite_query", "agent")

builder.add_conditional_edges(
    "agent",
    tools_condition,
    {
        "tools": "tools",
        END: "summarize",
    },
)

builder.add_edge("tools", "process")
builder.add_edge("process", "summarize")

builder.add_edge("summarize", END)

# graph = builder.compile() 
# from imported memory so
checkpointer = InMemorySaver()
graph = builder.compile(
    checkpointer=checkpointer
)