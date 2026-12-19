from langchain.agents import create_agent
from lc4_tools import git_blame_line           # from the previous station

agent = create_agent(
    model="google_genai:gemini-flash-latest",
    tools=[git_blame_line],
    system_prompt="You are a code historian. Always cite commit SHAs.",
)

result = agent.invoke({"messages": [{"role": "user", "content": "Who changed line 42 of app/auth.py?"}]})
for m in result["messages"]:
    m.pretty_print()                            # Human -> AI(tool_call) -> Tool -> AI(answer)

# Typed final answer instead of prose:
from pydantic import BaseModel
class Answer(BaseModel):
    sha: str
    author: str
    reason: str
agent2 = create_agent("google_genai:gemini-flash-latest", tools=[git_blame_line], response_format=Answer)
print(agent2.invoke({"messages": [...]})["structured_response"])