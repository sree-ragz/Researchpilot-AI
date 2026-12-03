from app.rag.ingestion import load_documents
from app.rag.chunking import split_documents
from app.rag.indexing import create_vector_index
from app.rag.pipeline import answer_from_documents


documents = load_documents("data/sample_documents")
nodes = split_documents(documents, chunk_size=512, chunk_overlap=50)
index = create_vector_index(nodes)
question = "What are the major challenges discussed in this document?"
result = answer_from_documents(index, question)
print("\nQUESTION:\n", result["question"])
print("\nANSWER:\n", result["answer"])
print("\nSOURCES:")
for source in result["sources"]:
    print(source["source"])
    print(source["content"][:200])
