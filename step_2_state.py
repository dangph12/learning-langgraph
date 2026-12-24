from langgraph.graph import StateGraph, START, END
from operator import add
from typing import Annotated
from typing_extensions import TypedDict


class State(TypedDict):
    topic: str
    status: str
    notes: Annotated[list[str], add]

def draft(state: State) -> dict:
    return {
        "status": "drafted",
        "notes": [f"Drafted: {state["topic"]}"]
    }

def review(state: State) -> dict:
    return {
        "status": "reviewed",
        "notes": [f"Reviewed: {state["topic"]}"]
    }

builder = StateGraph(State)  # ty: ignore[invalid-argument-type]
builder.add_node("draft", draft)
builder.add_node("review", review)

builder.add_edge(START, "draft")
builder.add_edge("draft", "review")
builder.add_edge("review", END)

graph = builder.compile()

result = graph.invoke({
    "topic": "LangGraph",
    "status": "new",
    "notes": []
})

print(result)