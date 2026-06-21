"""A WRITE-capable MCP server: a to-do list your AI can actually change.

Unlike a read-only tool, these tools MUTATE state — your assistant can add tasks,
mark them done, and list them, all saved to a local tasks.json next to this file.
No API key. Works on Windows, macOS, and Linux.

Demo in Claude:  "Add 'record episode 2' to my tasks."  then  "What's on my list?"
Run standalone:  uv run python tasks_server.py
"""
import json
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("tasks")
DB = Path(__file__).with_name("tasks.json")  # state lives right next to the script


def _load() -> list:
    return json.loads(DB.read_text()) if DB.exists() else []


def _save(tasks: list) -> None:
    DB.write_text(json.dumps(tasks, indent=2))


@mcp.tool()
def add_task(task: str) -> str:
    """Add a new task to the to-do list. (WRITE — creates a task.)"""
    tasks = _load()
    tasks.append({"task": task, "done": False})
    _save(tasks)
    return f"Added: {task!r}  (you now have {len(tasks)} task(s))."


@mcp.tool()
def complete_task(number: int) -> str:
    """Mark task #number as done — see list_tasks for the numbers. (WRITE — updates a task.)"""
    tasks = _load()
    if not 1 <= number <= len(tasks):
        return f"There's no task #{number}. Use list_tasks to see the numbers."
    tasks[number - 1]["done"] = True
    _save(tasks)
    return f"Completed: {tasks[number - 1]['task']!r}."


@mcp.tool()
def list_tasks() -> str:
    """List every task and whether it's done. (READ.)"""
    tasks = _load()
    if not tasks:
        return "Your to-do list is empty."
    return "\n".join(f"{i}. [{'x' if t['done'] else ' '}] {t['task']}"
                     for i, t in enumerate(tasks, 1))


if __name__ == "__main__":
    mcp.run()
