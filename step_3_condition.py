from typing import Literal

from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import END, START, MessagesState, StateGraph


class State(MessagesState):
    step: int
    draft: str
    approved: bool


def write_draft(state: State) -> dict:
    question = state["messages"][-1].content
    return {
        "draft": f"LangGraph can build workflows to answer: {question}",
        "messages": [AIMessage(content="Step 0: wrote the first draft")],
    }


def review(state: State) -> dict:
    approved = state["step"] >= 2
    decision = "approved" if approved else "needs revision"

    return {
        "approved": approved,
        "messages": [AIMessage(content=f"Review: {decision}")],
    }


def revise(state: State) -> dict:
    next_step = state["step"] + 1
    return {
        "step": next_step,
        "draft": f"Step {next_step} revision: LangGraph runs connected nodes",
        "messages": [AIMessage(content=f"Step {next_step}: revised the draft")],
    }


def route_after_review(state: State) -> Literal["revise", "finish"]:
    if state["approved"]:
        return "finish"
    return "revise"


builder = StateGraph(State)  # ty: ignore[invalid-argument-type]

builder.add_node("write_draft", write_draft)
builder.add_node("review", review)
builder.add_node("revise", revise)

builder.add_edge(START, "write_draft")
builder.add_edge("write_draft", "review")
builder.add_conditional_edges(
    "review", route_after_review, {"revise": "revise", "finish": END}
)

builder.add_edge("revise", "review")

graph = builder.compile()

for update in graph.stream(
    {
        "messages": [HumanMessage(content="What is LangGraph?")],
        "step": 0,
        "draft": "",
        "approved": False,
    },
    stream_mode="updates",
):
    for node_name, node_update in update.items():
        print(f"{node_name}: {node_update}")
