from app.rag.indexing import load_existing_index
from app.rag.retrieval import retrieve_chunks


index = load_existing_index()

question = "What are the major challenges in EV adoption?"

results = retrieve_chunks(
    index,
    question,
    top_k=3
)

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Score:", result.score)
    print("Content:", result.text)
    print("Metadata:", result.metadata)