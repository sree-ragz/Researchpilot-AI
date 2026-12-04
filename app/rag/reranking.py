from llama_index.core.postprocessor import SentenceTransformerRerank


def rerank_chunks(
    query: str,
    results: list,
    top_n: int = 3,
):
    reranker = SentenceTransformerRerank(
        model="cross-encoder/ms-marco-MiniLM-L-2-v2",
        top_n=top_n,
        device="cpu",
        keep_retrieval_score=True,
    )

    reranked_results = reranker.postprocess_nodes(
        results,
        query_str=query,
    )

    return reranked_results