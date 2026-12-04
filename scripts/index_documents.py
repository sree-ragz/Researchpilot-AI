from app.rag.ingestion import load_documents
from app.rag.chunking import split_documents
from app.rag.indexing import create_vector_index


documents = load_documents("data/sample_documents")

print("Documents loaded:", len(documents))

nodes = split_documents(
    documents,
    chunk_size=512,
    chunk_overlap=50
)

print("Chunks created:", len(nodes))

index = create_vector_index(nodes)

print("Documents indexed successfully in Qdrant!")