from langgraph.checkpoint.memory import InMemorySaver          # dev: lost on restart
from langgraph.checkpoint.sqlite import SqliteSaver            # pip install langgraph-checkpoint-sqlite
# prod: langgraph-checkpoint-postgres -> PostgresSaver

graph = builder.compile(checkpointer=InMemorySaver())
cfg = {"configurable": {"thread_id": "repo-x:app/auth.py:42"}}
graph.invoke({"path": "app/auth.py", "line": 42}, cfg)

snap = graph.get_state(cfg)              # .values (state), .next (what runs next), .config
for s in graph.get_state_history(cfg):   # newest first: every checkpoint
    print(s.config["configurable"]["checkpoint_id"], s.next)
graph.update_state(cfg, {"line": 43})    # edit state as if a node had written it

# Long-term memory shared ACROSS threads (user prefs, learned facts):
from langgraph.store.memory import InMemoryStore
graph = builder.compile(checkpointer=InMemorySaver(), store=InMemoryStore())
##$...