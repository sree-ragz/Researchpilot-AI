from app.llm.gemini import generate_text
from app.rag.prompts import RAG_SYSTEM_PROMPT


def generate_answer(context: str, question: str) -> str:
    return generate_text(
        system=RAG_SYSTEM_PROMPT.format(context=context),
        user=question,
    )
