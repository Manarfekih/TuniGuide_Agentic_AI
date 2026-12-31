
import sqlite3

from config import DB_PATH
from llm import get_llm
from agents.prompts.sql_prompt import SQL_SYSTEM_PROMPT
from agents.guardrails.sql_guardrails import validate_sql


# Generate SQL using the LLM
def generate_sql(question):

    prompt = f"""
{SQL_SYSTEM_PROMPT}

User question: {question}
"""

    response = get_llm().invoke(prompt)

    return response.content.strip()


# Execute SQL safely in read-only mode
def execute_sql(query):

    if not DB_PATH.exists():
        raise FileNotFoundError("Database not found. Run scripts/init_db.py.")

    safe_query = validate_sql(query)

    # Open database in read-only mode
    database_uri = DB_PATH.resolve().as_uri() + "?mode=ro"

    connection = sqlite3.connect(database_uri, uri=True)
    connection.row_factory = sqlite3.Row

    try:
        rows = connection.execute(safe_query).fetchmany(100)
        return [dict(row) for row in rows]

    finally:
        connection.close()
