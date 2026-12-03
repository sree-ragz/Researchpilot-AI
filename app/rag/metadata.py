
def add_document_metadata(documents):
    for document in documents:
        document.metadata["project"] = "researchpilot"
        document.metadata["document_type"] = "research"
    return documents
