from llama_index.core import VectorStoreIndex
from app.rag.embeddings import configure_embeddings


def create_vector_index(nodes):
    configure_embeddings()
    return VectorStoreIndex(nodes, show_progress=True)
