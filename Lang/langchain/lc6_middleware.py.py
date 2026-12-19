from langchain.agents import create_agent
from langchain.agents.middleware import (
    ModelCallLimitMiddleware, HumanInTheLoopMiddleware, PIIMiddleware,
    before_model, wrap_tool_call, AgentState,
)
from langchain.messages import ToolMessage
from langgraph.checkpoint.memory import InMemorySaver
from lc4_tools import git_blame_line, delete_branch

@before_model
def log_size(state: AgentState, runtime) -> dict | None:
    print("messages so far:", len(state["messages"]))
    return None                                   # return a dict to update state, None for no change

@wrap_tool_call
def safe_tools(request, handler):
    try:
        return handler(request)                   # run the real tool
    except Exception as e:                        # turn crashes into something the model can read
        return ToolMessage(content=f"Tool failed: {e}", tool_call_id=request.tool_call["id"])

agent = create_agent("google_genai:gemini-flash-latest",
    tools=[git_blame_line, delete_branch],
    middleware=[
        log_size, safe_tools,
        PIIMiddleware("email", strategy="redact", apply_to_input=True),
        ModelCallLimitMiddleware(run_limit=8),                       # stop infinite loops
        HumanInTheLoopMiddleware(interrupt_on={"delete_branch": True}),  # pause for approval
    ],
    checkpointer=InMemorySaver(),   # human-in-the-loop NEEDS a checkpointer (state must survive the pause)
)