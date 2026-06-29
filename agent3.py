from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    name: str
    age: int
    skill: str
    result: str

graph = StateGraph(AgentState)

def greeting_agent(state: AgentState) -> AgentState:
    state["result"] = "Hey " + state["name"] + " You are learning LangGraph!"
    return state

def skill_agent(state: AgentState) -> AgentState:
    state["result"] = state["result"] + " " + state["skill"] + " is a great skill to have."
    return state

graph.add_node("greeting", greeting_agent)
graph.add_node("skill", skill_agent)
initial_state: AgentState = {"name": "Jabir", "age": 24, "skill": "Python"}

graph.add_edge(START, "greeting")
graph.add_edge("greeting", "skill")
graph.add_edge("skill", END)
app = graph.compile()
result = app.invoke(initial_state)

print(result)