from app.rag.advanced_retrieval import retrieve_and_rerank
from app.rag.context_builder import build_context
from app.rag.generation import generate_answer
from app.schemas.evidence import RAGResponse, SourceReference


def answer_from_documents(
    index,
    question: str,
    candidate_count: int = 10,
    final_count: int = 3,
) -> RAGResponse:

    # 1. Retrieve and rerank
    results = retrieve_and_rerank(
        index=index,
        query=question,
        candidate_count=candidate_count,
        final_count=final_count,
    )

    # 2. Handle no results
    if not results:
        return RAGResponse(
            question=question,
            answer="I couldn't find relevant information in the uploaded documents.",
            sources=[],
        )

    # 3. Build context and source references
    context, sources = build_context(results)

    # 4. Generate answer using Gemini
    answer = generate_answer(
        context=context,
        question=question,
    )

    # 5. Return structured response
    return RAGResponse(
        question=question,
        answer=answer,
        sources=[
            SourceReference(**source)
            for source in sources
        ],
    )