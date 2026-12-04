from app.rag.indexing import load_existing_index
from app.rag.retrieval import retrieve_candidates
from app.rag.reranking import rerank_chunks

index = load_existing_index()

query = "how AI will impact in future?"

# Retrieve 10 candidates
candidates = retrieve_candidates(
    index,
    query,
    candidate_count=10,
)

print("\nBEFORE RERANKING")

for i, result in enumerate(candidates, start=1):
    print(f"\nRank: {i}")
    print("Score:", result.score)
    print("Content:", result.text[:300])

# Rerank and keep the top 3
reranked = rerank_chunks(
    query,
    candidates,
    top_n=3,
)

print("\nAFTER RERANKING")

for i, result in enumerate(reranked, start=1):
    print(f"\nRank: {i}")
    print("Reranker score:", result.score)
    print(
        "Original retrieval score:",
        result.node.metadata.get("retrieval_score"),
    )
    print("Content:", result.text[:300])