"""Test BOTH servers without Claude — a READ demo and a WRITE demo.

This is what an AI app does under the hood, minus the model. Cross-platform: it
launches each server with `sys.executable`, so it runs on Windows, macOS, and Linux.

    uv run python client.py
"""
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).parent


async def run(server: str, calls: list[tuple[str, dict]]) -> None:
    params = StdioServerParameters(command=sys.executable, args=[str(HERE / server)])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            names = [t.name for t in (await session.list_tools()).tools]
            print(f"\n{server}  tools: {names}")
            for tool, args in calls:
                res = await session.call_tool(tool, args)
                print(f"  {tool}({args}) -> {res.content[0].text}")


async def main() -> None:
    await run("weather_server.py", [("get_weather", {"city": "Tokyo"})])           # READ
    await run("tasks_server.py", [("add_task", {"task": "record episode 2"}),       # WRITE
                                  ("complete_task", {"number": 1}),                  # WRITE
                                  ("list_tasks", {})])                              # READ


if __name__ == "__main__":
    asyncio.run(main())
