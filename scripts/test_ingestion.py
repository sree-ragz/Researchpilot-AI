from app.rag.ingestion import load_documents


documents = load_documents("data/sample_documents")
print("Total documents:", len(documents))
for document in documents:
    print("\nDocument metadata:")
    print(document.metadata)
    print("\nDocument content:")
    print(document.text[:500])
