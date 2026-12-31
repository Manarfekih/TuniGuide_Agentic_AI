
import asyncio
import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# Path to the MCP server
SERVER_PATH = Path(__file__).resolve().parent / "mcp_server.py"


# Connect to the MCP server and call its SQL tool
async def call_sql_mcp_tool(question: str):

    # Define how to start the server
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)],
        env=os.environ.copy()
    )

    # Open communication with the server
    async with stdio_client(server) as (read, write):

        # Create and initialize the MCP session
        async with ClientSession(read, write) as session:
            await session.initialize()

            # Call the SQL tool exposed by the server
            result = await session.call_tool(
                "query_tourism_database",
                {"question": question}
            )

            # Check whether the tool returned an error
            if result.isError:
                raise RuntimeError("SQL MCP tool failed.")

            # Return the tool's result
            if result.structuredContent:
                return result.structuredContent

            for item in result.content:
                if hasattr(item, "text"):
                    return json.loads(item.text)

            raise ValueError("The MCP server returned no result.")


# Synchronous function used by the SQL Agent
def query_sql_mcp(question: str):
    return asyncio.run(call_sql_mcp_tool(question))
