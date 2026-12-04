from app.rag.indexing import load_existing_index
from app.rag.pipeline import answer_from_documents

index = load_existing_index()

question = "What are the major challenges in EV adoption in India?"

response = answer_from_documents(
    index=index,
    question=question,
    candidate_count=10,
    final_count=3,
)

print("\nQUESTION")
print(response.question)

print("\nANSWER")
print(response.answer)

print("\nSOURCES")

for source in response.sources:
    print(f"\nSource ID: {source.source_id}")
    print(f"File: {source.file_name}")
    print(f"Score: {source.relevance_score}")
    print(f"Content: {source.text[:300]}")