
from mcp.server.fastmcp import FastMCP

from agents.guardrails.sql_guardrails import check_user_question
from agents.tools.sql_tool import generate_sql, execute_sql


# Create the MCP server
mcp = FastMCP("TuniGuide SQL Server")


@mcp.tool()
def query_tourism_database(question: str) -> dict:
    """
    Answer a tourism database question using validated,
    read-only SQL queries.
    """

    is_safe, error = check_user_question(question)

    if not is_safe:
        return {"error": error}

    try:
        sql_query = generate_sql(question)

        rows = execute_sql(sql_query)

        return {
            "question": question,
            "sql": sql_query,
            "results": rows,
            "row_count": len(rows)
        }

    except Exception as error:
        return {"error": str(error)}


if __name__ == "__main__":
    mcp.run(transport="stdio")
