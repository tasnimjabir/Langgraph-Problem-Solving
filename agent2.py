from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    name: str
    values: list[int]
    operation: str
    result: str

graph = StateGraph(AgentState)

def calculate_agent(state: AgentState) -> AgentState:
    if state["operation"] == "sum":
        state["result"] = str(sum(state["values"]))
    elif state["operation"] == "product":
        result = 1
        for val in state["values"]:
            result *= val
        state["result"] = str(result)
    else:
        state["result"] = "Unsupported operation"
    state["result"] = "Hello " + state["name"] + ", the result is: " + state["result"]
    return state

graph.add_node("calculate", calculate_agent)

graph.add_edge(START, "calculate")
graph.add_edge("calculate", END)
app = graph.compile()
result = app.invoke({"name": "Jabir", "values": [1, 2, 3, 4], "operation": "product", "result": ""})

print(result)