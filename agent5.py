from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
import random

class AgentState(TypedDict):
    random_input: List[int]
    random_number: List[int]
    name: str
    result: str

graph = StateGraph(AgentState)

def greeting_agent(state: AgentState) -> AgentState:
    state["result"] = "Hey " + state["name"] + " Generate Random Numbers!"
    return state

def random_agent(state: AgentState) -> AgentState:
    state["random_number"].append(random.randint(0,10))
    print("Generated Numbers:", state["random_number"][-1])
    return state

def check_agent(state: AgentState) -> AgentState:
    if len(state["random_number"]) >= 5:
        return "loop_end"
    else:
        for num in state["random_input"]:
            if num == state["random_number"][-1]:
                return "loop_end"
        return "random_agent"

graph.add_node("greeting", greeting_agent)
graph.add_node("random", random_agent)
initial_state: AgentState = {"random_input": [1, 2, 3, 4, 5], "random_number": [], "name": "Jabir", "result": ""}

graph.add_edge(START, "greeting")
graph.add_edge("greeting", "random")
graph.add_conditional_edges("random", check_agent, {
    "random_agent": "random",
    "loop_end": END
})
graph.add_edge("random", END)
app = graph.compile()
result = app.invoke(initial_state)

print(result)