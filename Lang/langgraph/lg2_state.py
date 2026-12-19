import operator
from typing import Annotated, TypedDict
from langchain.messages import AnyMessage
from langgraph.graph.message import add_messages

class GitArcState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]   # chat history: append / replace-by-id
    evidence: Annotated[list[str], operator.add]          # facts gathered: always append
    hops: int                                             # no reducer: overwrite
    target: dict                                          # {"path": ..., "line": ...}

# Shortcut when you only need messages:
from langgraph.graph import MessagesState                 # == {"messages": Annotated[list, add_messages]}
class MyState(MessagesState):
    hops: int