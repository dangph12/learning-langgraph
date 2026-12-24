from langchain_core.messages import AIMessage, HumanMessage

from langgraph.graph import END, START, MessagesState, StateGraph


def first_node(state: MessagesState):
    question = state["messages"][-1].content
    return {"messages": [AIMessage(content=f"First node heard: {question}")]}

def second_node(state: MessagesState):
    previous_message = state["messages"][-1].content
    return {"messages": [AIMessage(content=f"Second node heard: {previous_message}")]}

builder = StateGraph(MessagesState)  # ty: ignore[invalid-argument-type]
builder.add_node("first_node", first_node)
builder.add_node("second_node", second_node)

builder.add_edge(START, "first_node")
builder.add_edge("first_node", "second_node")
builder.add_edge("second_node", END)

graph = builder.compile()

result = graph.invoke(
    {"messages": [HumanMessage(content="What is LangGraph?")]}
)

for message in result["messages"]:
    print(f"{message.type}: {message.content}")