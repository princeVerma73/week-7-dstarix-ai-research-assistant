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