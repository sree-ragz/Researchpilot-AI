
def prepare_reranking_candidates(results):
    """Prepare retrieval results for a future actual reranker; this does not rerank."""
    return [
        {
            "text": result.text,
            "metadata": result.metadata,
            "retrieval_score": result.score,
        }
        for result in results
    ]
