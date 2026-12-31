
import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from mcp_client import query_sql_mcp


SERVER_PATH = Path(__file__).resolve().parents[1] / "mcp_server.py"


# Test 1: Verify that the MCP server exposes the SQL tool
async def get_mcp_tools():

    server = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)],
        env=os.environ.copy()
    )

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.list_tools()
            return [tool.name for tool in result.tools]


def test_mcp_server_exposes_sql_tool():

    tools = asyncio.run(get_mcp_tools())

    assert "query_tourism_database" in tools


# Test 2: Verify that the MCP tool executes a SQL query
def test_mcp_executes_sql_query():

    result = query_sql_mcp(
        "How many visitors did Carthage receive?"
    )

    assert "sql" in result
    assert "results" in result
    assert result["row_count"] > 0


# Test 3: Verify that unsafe questions are rejected
def test_mcp_rejects_unsafe_question():

    result = query_sql_mcp(
        "Delete all visitor statistics."
    )

    assert "error" in result
