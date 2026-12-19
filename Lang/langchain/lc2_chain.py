from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.chat_models import init_chat_model

prompt = ChatPromptTemplate.from_messages([
    ("system", "You summarise git commits for a {audience}."),
    ("human", "Commit message:\n{msg}"),
])
chain = prompt | init_chat_model("google_genai:gemini-flash-latest") | StrOutputParser()

print(chain.invoke({"audience": "new hire", "msg": "fix: guard null user in auth middleware"}))
print(chain.batch([{"audience": "PM", "msg": m} for m in ["feat: add SSO", "chore: bump deps"]]))