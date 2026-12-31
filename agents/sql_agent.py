
from mcp_client import query_sql_mcp


def run_sql_agent(question):

    try:
        # Call the SQL tool through the MCP client
        result = query_sql_mcp(question)

        # Handle errors returned by the MCP server
        if "error" in result:
            raise ValueError(result["error"])

        sql = result["sql"]
        rows = result["results"]

        return {
            "agent": "sql",
            "sql": sql,
            "answer": f"Found {len(rows)} result(s): {rows}",
            "rows": rows,
            "sources": [
                {
                    "type": "database",
                    "source": "data/agentic_tourism.db"
                }
            ],
            "sufficient": bool(rows),
            "error": None
        }

    except Exception as error:
        return {
            "agent": "sql",
            "sql": None,
            "answer": "",
            "rows": [],
            "sources": [],
            "sufficient": False,
            "error": str(error)
        }
