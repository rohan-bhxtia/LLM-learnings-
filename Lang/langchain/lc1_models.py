from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, HumanMessage

# "provider:model". Swap "google_genai:..." for "anthropic:..." and nothing else changes.
model = init_chat_model("google_genai:gemini-flash-latest")

msgs = [
    SystemMessage("You explain git concepts in one short paragraph."),
    HumanMessage("What does git blame tell me?"),
]
reply = model.invoke(msgs)            # -> AIMessage
print(reply.content)
print(reply.usage_metadata)           # input/output token counts: log these in prod

for chunk in model.stream(msgs):      # streaming: chunks are AIMessageChunk
    print(chunk.text, end="", flush=True)

# Shorthand: plain dicts work too
model.invoke([{"role": "user", "content": "hi"}])