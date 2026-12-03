from app.rag.ingestion import load_documents
from app.rag.chunking import split_documents
from app.rag.indexing import create_vector_index
from app.rag.retrieval import retrieve_chunks


documents = load_documents("data/sample_documents")
print("Documents loaded:", len(documents))
nodes = split_documents(documents, chunk_size=512, chunk_overlap=50)
print("Chunks created:", len(nodes))
index = create_vector_index(nodes)
print("Vector index created successfully!")
results = retrieve_chunks(index, "What are the major challenges in EV adoption?", top_k=3)
for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Score:", result.score)
    print("Content:\n", result.text)
    print("Metadata:\n", result.metadata)
