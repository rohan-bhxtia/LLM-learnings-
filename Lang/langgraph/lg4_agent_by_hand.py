from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain.chat_models import init_chat_model
from lc4_tools import git_blame_line

tools = [git_blame_line]
llm = init_chat_model("google_genai:gemini-flash-latest").bind_tools(tools)

def call_model(state: MessagesState) -> dict:
    return {"messages": [llm.invoke(state["messages"])]}     # appended by add_messages

b = StateGraph(MessagesState)
b.add_node("model", call_model)
b.add_node("tools", ToolNode(tools))                         # runs every tool_call in the last AIMessage

b.add_edge(START, "model")
b.add_conditional_edges("model", tools_condition)            # tool_calls? -> "tools", else -> END
b.add_edge("tools", "model")                                 # THE LOOP
graph = b.compile()

# Your own router, when business rules decide:
def route(state) -> str:
    if state["hops"] >= 5:      
        return "synthesize"      # hard cap: your code decides, not the LLM
    if state["messages"][-1].tool_calls: 
        return "tools"
    return "synthesize"
# b.add_conditional_edges("model", route, ["tools", "synthesize"])