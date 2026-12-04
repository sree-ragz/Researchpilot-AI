from pydantic import BaseModel, Field


class SourceReference(BaseModel):
    source_id: str
    file_name: str
    text: str
    relevance_score: float | None = None


class RAGResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceReference] = Field(default_factory=list)