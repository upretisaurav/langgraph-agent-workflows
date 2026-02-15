from typing import TypedDict, Literal
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver


class AgentState(TypedDict):
    topic: str
    summary: str
    feedback: str
    approved: bool


llm = ChatOllama(model="qwen2.5-coder:14b", temperature=0)


def summarizer(state: AgentState):
    print("--- AI IS GENERATING/REFINING SUMMARY ---")

    if state.get("feedback"):
        prompt = f"Refine this summary: {state['summary']}. Feedback: {state['feedback']}. Make it 1 sentence."
    else:
        prompt = f"Summarize {state['topic']} in 1 sentence."

    res = llm.invoke(prompt)
    return {"summary": res.content, "feedback": "", "approved": False}


def human_approval(state: AgentState):
    print(f"\n--- HUMAN REVIEW REQUIRED ---")
    print(f"AI Draft: {state['summary']}")
    choice = input("Do you approve this? (yes/no): ").lower()

    if choice == "yes":
        return {"approved": True}
    else:
        feedback = input("How should I change it? ")
        return {"approved": False, "feedback": feedback}


def router(state: AgentState) -> Literal["summarizer", "end"]:
    if state["approved"]:
        return "end"
    return "summarizer"


workflow = StateGraph(AgentState)
workflow.add_node("summarizer", summarizer)
workflow.add_node("human_approval", human_approval)

workflow.add_edge(START, "summarizer")
workflow.add_edge("summarizer", "human_approval")


workflow.add_conditional_edges(
    "human_approval", router, {"summarizer": "summarizer", "end": END}
)

app = workflow.compile(checkpointer=MemorySaver())

if __name__ == "__main__":
    config = {"configurable": {"thread_id": "v1"}}
    app.invoke({"topic": "AI Orchestration in Nepal", "approved": False}, config)
