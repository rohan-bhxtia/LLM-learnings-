from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class S(TypedDict):
    path: str
    line: int
    sha: str
    report: str

def blame(state: S) -> dict:
    return {"sha": "a1b2c3d"}                                  # pretend we ran git blame

def write_report(state: S) -> dict:
    return {"report": f"{state['path']}:{state['line']} last changed in {state['sha']}"}

builder = StateGraph(S)
builder.add_node("blame", blame)
builder.add_node("write_report", write_report)
builder.add_edge(START, "blame")
builder.add_edge("blame", "write_report")
builder.add_edge("write_report", END)
graph = builder.compile()

print(graph.invoke({"path": "app/auth.py", "line": 42}))
print(graph.get_graph().draw_mermaid())                       # paste into mermaid.live to see it