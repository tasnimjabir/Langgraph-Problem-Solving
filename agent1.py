from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    massege: str

graph = StateGraph(AgentState)

def greeting_agent(state: AgentState) -> AgentState:
    state["massege"] = "Hey " + state["massege"] + " You are learning LangGraph!"
    return state

graph.add_node("greeting", greeting_agent)
initial_state: AgentState = {"massege": "Jabir"}

graph.add_edge(START, "greeting")
graph.add_edge("greeting", END)
app = graph.compile()
result = app.invoke(initial_state)

print(result)