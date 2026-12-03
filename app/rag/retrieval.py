
def retrieve_chunks(index, query: str, top_k: int = 3):
    retriever = index.as_retriever(similarity_top_k=top_k)
    return retriever.retrieve(query)
