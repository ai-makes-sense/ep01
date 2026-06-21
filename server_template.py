"""MCP server BOILERPLATE — copy this file and make it your own.

An MCP server can expose three kinds of things (keep what you need, delete the rest):
  @mcp.tool()      an ACTION your AI can take       (e.g. send_email, search_db)
  @mcp.resource()  INFO your AI can read            (e.g. a file, a config, a record)
  @mcp.prompt()    a SHORTCUT the user can trigger  (a saved, reusable prompt)

Run:  uv run python server_template.py
Then point Claude at it (see README.md) — same steps as the weather server.
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("my-server")  # TODO: name your server


@mcp.tool()
def do_something(query: str) -> str:
    """TODO: describe what this does — the AI reads this text to decide when to call it."""
    # TODO: replace with your real logic: call an API, read a file, run a query, etc.
    return f"You asked: {query!r}. Replace this with something useful!"


# --- optional: expose readable info -------------------------------------------
# @mcp.resource("data://example")
# def example_info() -> str:
#     return "Some context your app can read in (a file's contents, settings, ...)."


# --- optional: a reusable prompt shortcut -------------------------------------
# @mcp.prompt()
# def summarize(topic: str) -> str:
#     return f"Summarize {topic} in three short bullet points."


if __name__ == "__main__":
    mcp.run()
