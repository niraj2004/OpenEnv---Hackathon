import os
import tempfile
from llama_index.core import SimpleDirectoryReader, Document
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.embeddings.google import GeminiEmbedding
from llama_index.vector_stores.postgres import PGVectorStore
from llama_index.core import Settings
from sqlalchemy import make_url


def ingest_document(file_content: bytes, filename: str, metadata: dict):
    """
    Ingestion pipeline:
    1. Save PDF temporarily
    2. Load with SimpleDirectoryReader
    3. Chunk with SentenceSplitter (300-500 words, 50-word overlap)
    4. Attach metadata per chunk
    5. Embed with Google embedding-001
    6. Store in pgvector
    """
    # Configure embeddings
    Settings.embed_model = GeminiEmbedding(
        model_name="models/embedding-001",
        api_key=os.getenv("GOOGLE_API_KEY"),
    )

    # Step 1: Save PDF to a temp directory
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = os.path.join(tmpdir, filename)
        with open(filepath, "wb") as f:
            f.write(file_content)

        # Step 2: Load with SimpleDirectoryReader
        documents = SimpleDirectoryReader(input_dir=tmpdir).load_data()

    # Step 3: Chunk documents
    splitter = SentenceSplitter(
        chunk_size=400,   # ~300-500 words
        chunk_overlap=50,
    )
    nodes = splitter.get_nodes_from_documents(documents)

    # Step 4: Attach metadata to each chunk
    for node in nodes:
        node.metadata.update(metadata)

    # Step 5 & 6: Embed and store in pgvector
    db_url = os.getenv("SUPABASE_DB_URL")
    url = make_url(db_url)

    vector_store = PGVectorStore.from_params(
        database=url.database,
        host=url.host,
        password=url.password,
        port=str(url.port),
        user=url.username,
        table_name="document_chunks",
        embed_dim=768,
    )

    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    VectorStoreIndex(
        nodes=nodes,
        storage_context=storage_context,
    )

    return len(nodes)
