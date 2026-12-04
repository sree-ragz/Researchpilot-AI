from qdrant_client import QdrantClient
from llama_index.vector_stores.qdrant import QdrantVectorStore

from app.rag.embeddings import configure_embeddings

COLLECTION_NAME = "researchpilot_documents_hybrid"


def get_qdrant_client():
    return QdrantClient(url="http://localhost:6333")


def get_vector_store():
    configure_embeddings()

    client = get_qdrant_client()

    vector_store = QdrantVectorStore(
        collection_name=COLLECTION_NAME,
        client=client,
        enable_hybrid=True,
        fastembed_sparse_model="Qdrant/bm25",
        batch_size=20,
    )

    return vector_store


def configure_qdrant():
    return get_vector_store()