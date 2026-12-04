from app.rag.retrieval import retrieve_candidates
from app.rag.reranking import rerank_chunks


def retrieve_and_rerank(
    index,
    query: str,
    candidate_count: int = 10,
    final_count: int = 3,
):
    # Stage 1: Hybrid retrieval
    candidates = retrieve_candidates(
        index,
        query,
        candidate_count=candidate_count,
    )

    # Stage 2: Reranking
    final_results = rerank_chunks(
        query,
        candidates,
        top_n=final_count,
    )

    return final_results