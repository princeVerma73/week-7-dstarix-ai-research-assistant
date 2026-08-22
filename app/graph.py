from langgraph.graph import StateGraph, START, END

from app.state import ResearchState
from app.nodes import agent_node

builder = StateGraph(ResearchState)

builder.add_node("agent", agent_node)

builder.add_edge(START, "agent")
builder.add_edge("agent", END)

graph = builder.compile()