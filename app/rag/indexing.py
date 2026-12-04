from llama_index.core import StorageContext, VectorStoreIndex

from app.rag.qdrant_store import configure_qdrant


def create_vector_index(nodes):
    vector_store = configure_qdrant()

    storage_context = StorageContext.from_defaults(
        vector_store=vector_store
    )

    index = VectorStoreIndex(
        nodes,
        storage_context=storage_context,
        show_progress=True
    )

    return index

    
def load_existing_index():
    vector_store = configure_qdrant()

    index = VectorStoreIndex.from_vector_store(
        vector_store=vector_store
    )

    return index