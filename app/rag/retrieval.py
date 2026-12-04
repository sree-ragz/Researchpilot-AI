def retrieve_chunks(index, query: str, top_k: int = 3):
    retriever = index.as_retriever(
        vector_store_query_mode="hybrid",
        similarity_top_k=top_k,
        sparse_top_k=10,
    )

    results = retriever.retrieve(query)

    return results
    
def retrieve_candidates(index, query: str, candidate_count: int = 10):
    retriever = index.as_retriever(
        vector_store_query_mode="hybrid",
        similarity_top_k=candidate_count,
        sparse_top_k=candidate_count,
    )

    return retriever.retrieve(query)