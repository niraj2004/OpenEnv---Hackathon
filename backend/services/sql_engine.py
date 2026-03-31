import os
from sqlalchemy import create_engine
from llama_index.core import SQLDatabase, Settings
from llama_index.core.query_engine import NLSQLTableQueryEngine
from llama_index.llms.groq import Groq
from llama_index.embeddings.google import GeminiEmbedding
from prompts.system_prompts import get_sql_system_prompt


# Set global LlamaIndex settings so it never falls back to OpenAI
Settings.embed_model = GeminiEmbedding(
    model_name="models/embedding-001",
    api_key=os.getenv("GOOGLE_API_KEY"),
)
Settings.llm = Groq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
)


# List of all tables the SQL engine can query
SQL_TABLES = [
    "students",
    "faculty",
    "parents",
    "courses",
    "enrollments",
    "grades",
    "attendance",
    "books",
    "library_transactions",
    "fees",
    "scholarships",
    "placement_drives",
    "placement_applications",
    "notices",
]

_engine = None
_sql_database = None


def _get_sql_database():
    """Creates a singleton SQLDatabase wrapper around Supabase PostgreSQL."""
    global _engine, _sql_database
    if _sql_database is None:
        _engine = create_engine(os.getenv("SUPABASE_DB_URL"))
        _sql_database = SQLDatabase(
            engine=_engine,
            include_tables=SQL_TABLES,
        )
    return _sql_database


def get_sql_query_engine(user_context: dict) -> NLSQLTableQueryEngine:
    """
    Returns a NLSQLTableQueryEngine scoped to the user's role.
    The system prompt includes role-specific instructions so the LLM
    generates SQL with appropriate WHERE clauses.
    """
    sql_database = _get_sql_database()

    llm = Groq(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
    )

    system_prompt = get_sql_system_prompt(user_context)

    sql_engine = NLSQLTableQueryEngine(
        sql_database=sql_database,
        llm=llm,
        tables=SQL_TABLES,
        system_prompt=system_prompt,
    )

    return sql_engine
