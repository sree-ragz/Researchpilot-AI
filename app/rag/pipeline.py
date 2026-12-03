from app.rag.retrieval import retrieve_chunks
from app.rag.generation import generate_answer


def answer_from_documents(index, question: str, top_k: int = 3):
    results = retrieve_chunks(index, question, top_k=top_k)
    context_parts = []

    for i, result in enumerate(results, start=1):
        source = result.metadata.get("file_name", "Unknown source")
        context_parts.append(f"Source {i}: {source}\n\nContent:\n{result.text}")

    context = "\n\n".join(context_parts)
    answer = generate_answer(context=context, question=question)

    return {
        "question": question,
        "answer": answer,
        "sources": [
            {
                "source": result.metadata.get("file_name", "Unknown source"),
                "content": result.text,
                "score": result.score,
            }
            for result in results
        ],
    }
