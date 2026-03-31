import os
from sqlalchemy import make_url
from llama_index.core import VectorStoreIndex
from llama_index.core.vector_stores import MetadataFilters, MetadataFilter, FilterOperator
from llama_index.vector_stores.postgres import PGVectorStore
from llama_index.embeddings.google import GeminiEmbedding
from llama_index.llms.groq import Groq
from llama_index.core import Settings


_vector_store = None


def _get_vector_store() -> PGVectorStore:
    """Creates a singleton PGVectorStore connected to Supabase pgvector."""
    global _vector_store
    if _vector_store is None:
        db_url = os.getenv("SUPABASE_DB_URL")
        url = make_url(db_url)

        _vector_store = PGVectorStore.from_params(
            database=url.database,
            host=url.host,
            password=url.password,
            port=str(url.port),
            user=url.username,
            table_name="document_chunks",
            embed_dim=768,  # Google embedding-001 dimension
        )
    return _vector_store


def _build_metadata_filters(user_context: dict) -> MetadataFilters:
    """
    Builds metadata filters based on the user's role.
    These filters are applied BEFORE vector similarity search,
    ensuring users only retrieve documents they're permitted to see.
    """
    role = user_context["role"]
    filters = []

    if role == "student":
        # Students can see docs targeted at 'all', 'students', or their department
        filters.append(
            MetadataFilter(
                key="audience",
                value=["all", "students", user_context.get("department", "all")],
                operator=FilterOperator.IN,
            )
        )

    elif role == "faculty":
        filters.append(
            MetadataFilter(
                key="audience",
                value=["all", "faculty", user_context.get("department", "all")],
                operator=FilterOperator.IN,
            )
        )

    elif role == "parent":
        # Parents can only see general notices
        filters.append(
            MetadataFilter(
                key="audience",
                value=["all", "students"],
                operator=FilterOperator.IN,
            )
        )

    # Admin has no filters — sees everything
    if filters:
        return MetadataFilters(filters=filters)
    return None


def get_rag_query_engine(user_context: dict):
    """
    Returns a VectorStoreIndex query engine with metadata filters
    applied based on the user's role.
    """
    # Configure global settings
    Settings.embed_model = GeminiEmbedding(
        model_name="models/embedding-001",
        api_key=os.getenv("GOOGLE_API_KEY"),
    )
    Settings.llm = Groq(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
    )

    vector_store = _get_vector_store()
    index = VectorStoreIndex.from_vector_store(vector_store=vector_store)

    metadata_filters = _build_metadata_filters(user_context)

    query_engine = index.as_query_engine(
        similarity_top_k=5,
        filters=metadata_filters,
    )

    return query_engine
