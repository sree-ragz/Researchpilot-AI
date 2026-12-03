from functools import lru_cache
from typing import TypeVar

from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel

from app.config import settings

T = TypeVar("T", bound=BaseModel)


@lru_cache
def get_gemini_model() -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(
        model=settings.gemini_model,
        google_api_key=settings.google_api_key,
        max_retries=2,
        timeout=60,
    )


def generate_text(system: str, user: str) -> str:
    """Send a system + user prompt to Gemini and return the text reply."""
    response = get_gemini_model().invoke([("system", system), ("human", user)])
    # .text joins the text parts, even when newer Gemini models return content as a list
    return response.text


def generate_structured(system: str, user: str, schema: type[T]) -> T:
    """Ask Gemini for output that matches a Pydantic schema and return the validated object."""
    structured_llm = get_gemini_model().with_structured_output(schema)
    return structured_llm.invoke([("system", system), ("human", user)])
