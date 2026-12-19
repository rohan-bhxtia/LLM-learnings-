import subprocess
from langchain.tools import tool
from langchain.chat_models import init_chat_model

@tool
def git_blame_line(path: str, line: int) -> str:
    """Return the commit SHA, author and date that last changed one line of a file.
    Use this first when asked who or what last touched a specific line."""
    out = subprocess.run(
        ["git", "blame", "-L", f"{line},{line}", "--porcelain", path],   # list args: no shell injection
        capture_output=True, text=True, timeout=10,
    )
    return out.stdout[:2000] or out.stderr[:500]     # cap output: tokens cost money

@tool
def delete_branch(name: str) -> str:
    """Delete a local git branch by name. Only works if the branch is already merged.
    Destructive: use only when the user explicitly asks to delete a branch."""
    out = subprocess.run(
        ["git", "branch", "-d", name],    # -d (not -D): git refuses to delete unmerged work
        capture_output=True, text=True, timeout=10,
    )
    return out.stdout[:500] or out.stderr[:500]

if __name__ == "__main__":    # demo only runs with `python lc4_tools.py`, not on import
    print(git_blame_line.name, git_blame_line.args)      # inspect what the model will see

    model = init_chat_model("google_genai:gemini-flash-latest").bind_tools([git_blame_line])
    ai = model.invoke("Who last changed line 42 of app/auth.py?")
    print(ai.tool_calls)
    # [{'name': 'git_blame_line', 'args': {'path': 'app/auth.py', 'line': 42}, 'id': '...'}]
    # Note: nothing ran yet. The model only ASKED. Running it is the agent loop's job (next station).
