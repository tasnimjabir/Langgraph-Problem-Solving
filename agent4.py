from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display

class AgentState(TypedDict):
    first_number: int
    second_number: int
    third_number: int
    first_operation: str
    second_operation: str
    result: int

graph = StateGraph(AgentState)

def decide(state: AgentState) -> AgentState:
    if state["first_operation"] == "add":
        return "add"
    elif state["first_operation"] == "multiply":
        return "multiply"
    else:
        return "unknown"
    
def add_agent(state: AgentState) -> AgentState:
    total = state["first_number"] + state["second_number"]
    state["result"] = total
    return state

def multiply_agent(state: AgentState) -> AgentState:
    product = state["first_number"] * state["second_number"]
    state["result"] = product
    return state

def decide2(state: AgentState) -> AgentState:
    if state["second_operation"] == "add":
        return "add"
    elif state["second_operation"] == "multiply":
        return "multiply"
    else:
        return "unknown"
    
def add_agent2(state: AgentState) -> AgentState:
    total = state["result"] + state["third_number"]
    state["result"] = total
    return state

def multiply_agent2(state: AgentState) -> AgentState:
    product = state["result"] * state["third_number"]
    state["result"] = product
    return state

graph.add_node("router1", lambda state:state)
graph.add_node("router2", lambda state:state)
graph.add_node("add_agent", add_agent)
graph.add_node("multiply_agent", multiply_agent)
graph.add_node("add_agent2", add_agent2)
graph.add_node("multiply_agent2", multiply_agent2)
initial_state: AgentState = {"first_number": 10, "second_number": 20, "third_number": 30, "first_operation": "add", "second_operation": "multiply", "result": ""}

graph.add_edge(START, "router1")
graph.add_conditional_edges("router1", decide, {
    "add": "add_agent",
    "multiply": "multiply_agent"
})

graph.add_edge("add_agent", "router2")
graph.add_edge("multiply_agent", "router2")
graph.add_conditional_edges("router2", decide2, {
    "add": "add_agent2",
    "multiply": "multiply_agent2"
})

graph.add_edge("add_agent2", END)
graph.add_edge("multiply_agent2", END)

app = graph.compile()
result = app.invoke(initial_state)

img = Image(app.get_graph().draw_mermaid_png())
print(type(img))
display(img)

print(result)