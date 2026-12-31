
import re
import sqlglot
from sqlglot import exp


ALLOWED_TABLES = {
    "heritage_sites",
    "visitor_statistics",
    "cultural_events"
}


def check_user_question(question):

    if not question or not question.strip():
        return False, "Question cannot be empty."

    forbidden_words = (
        r"\b(delete|drop|truncate|update|insert|alter|"
        r"modify|overwrite|erase|remove|clear)\b"
    )

    if re.search(forbidden_words, question, re.IGNORECASE):
        return False, "Database modifications are not allowed."

    return True, None


def validate_sql(query):

    statements = sqlglot.parse(query, read="sqlite")

    if len(statements) != 1 or statements[0] is None:
        raise ValueError("Only one SQL statement is allowed.")

    sql = statements[0]

    if not isinstance(sql, (exp.Select, exp.Union)):
        raise ValueError("Only SELECT queries are allowed.")

    tables = {
        table.name.lower()
        for table in sql.find_all(exp.Table)
    }

    if not tables or not tables.issubset(ALLOWED_TABLES):
        raise ValueError("Unauthorized database table.")

    return sql.sql(dialect="sqlite")
