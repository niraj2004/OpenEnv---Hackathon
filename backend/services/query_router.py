from llama_index.core.query_engine import RouterQueryEngine
from llama_index.core.selectors import LLMSingleSelector
from llama_index.core.tools import QueryEngineTool
from services.sql_engine import get_sql_query_engine
from services.rag_engine import get_rag_query_engine


def get_query_router(user_context: dict) -> RouterQueryEngine:
    """
    Returns a RouterQueryEngine that intelligently routes queries to either:
    - SQL engine (for structured data: grades, attendance, fees, library, placements)
    - RAG engine (for documents: notices, circulars, syllabi, placement JDs)

    The LLM selector automatically classifies each incoming query.
    """
    sql_engine = get_sql_query_engine(user_context)
    rag_engine = get_rag_query_engine(user_context)

    sql_tool = QueryEngineTool.from_defaults(
        query_engine=sql_engine,
        description=(
            "Use this tool for queries about structured academic data — "
            "student grades, CGPA, attendance percentage, fee status, "
            "library books and fines, placement drives and applications, "
            "course details, timetable, exam schedule, scholarship status. "
            "Use this for any query that needs real numbers, counts, or statuses "
            "from the database."
        ),
    )

    rag_tool = QueryEngineTool.from_defaults(
        query_engine=rag_engine,
        description=(
            "Use this tool for queries about documents, notices, and circulars — "
            "exam schedules posted as notices, holiday calendars, syllabus content, "
            "placement company job descriptions, campus event announcements, "
            "fee payment deadline circulars. Use this for any query about "
            "information published in PDF documents or official notices."
        ),
    )

    router = RouterQueryEngine(
        selector=LLMSingleSelector.from_defaults(),
        query_engine_tools=[sql_tool, rag_tool],
    )

    return router
