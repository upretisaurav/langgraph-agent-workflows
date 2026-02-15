import operator
from typing import Annotated, TypedDict, List
from typing_extensions import Literal
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):
    topic: str
    research_notes: str
    summary: str
    iterations: int


llm = ChatOllama(model="qwen2.5-coder:14b", temperature=0)


def researcher(state: AgentState):
    print("---RESEARCHER WORKING---")
    prompt = f"Provide 3 deep technical facts about {state['topic']}. Be concise."
    response = llm.invoke(prompt)
    return {"research_notes": response.content, "iterations": 0}


def summarizer(state: AgentState):
    print("---SUMMARIZER WORKING---")
    prompt = f"Based on these notes: {state['research_notes']}, write a 1-sentence executive summary."
    response = llm.invoke(prompt)
    return {"summary": response.content, "iterations": state.get("iterations", 0) + 1}


def router(state: AgentState) -> Literal["to_summarizer", "to_end"]:
    words = len(state["summary"].split())
    print(f"--- REVIEWER CHECKING: {words} words ---")

    if words > 20 and state["iterations"] < 3:
        print("REJECTED: Too long. Sending back...")
        return "to_summarizer"
    return "to_end"


workflow = StateGraph(AgentState)

workflow.add_node("researcher", researcher)
workflow.add_node("summarizer", summarizer)

workflow.add_edge(START, "researcher")
workflow.add_edge("researcher", "summarizer")

workflow.add_conditional_edges(
    "summarizer", router, {"to_summarizer": "summarizer", "to_end": END}
)

app = workflow.compile()

if __name__ == "__main__":
    inputs = {"topic": "Human in the Loop (HITL) in AI systems"}
    result = app.invoke(inputs)

    print("\n---FINAL RESULT---")
    print("Summary:", result["summary"])
