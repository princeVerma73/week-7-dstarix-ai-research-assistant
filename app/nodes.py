from app.state import ResearchState
from llm.model import llm

def agent_node(state: ResearchState):
    question = state["user_query"]
    response = llm.invoke(
        f"""
You are an AI Research Assistant.
Answer the user's question clearly and concisely.
User question:
{question}
"""
    )
    return {
        "final_summary": response.content
    }