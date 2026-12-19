from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain.tools import tool

docs = [Document(page_content=msg, metadata={"sha": sha}) for sha, msg in commits]   # your git log
chunks = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100).split_documents(docs)

store = Chroma.from_documents(
    chunks,
    embedding=GoogleGenerativeAIEmbeddings(model="gemini-embedding-001"),  # check current name in Google's model list
    persist_directory="./chroma_commits",
)
retriever = store.as_retriever(search_kwargs={"k": 5})

@tool
def search_commit_history(query: str) -> str:
    """Semantic search over commit messages. Use when the user asks about a topic or
    feature ('when did we add rate limiting?') rather than a specific line."""
    hits = retriever.invoke(query)
    return "\n".join(f"{d.metadata['sha'][:8]}: {d.page_content[:200]}" for d in hits)