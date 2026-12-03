from pydantic import BaseModel, Field


class ResearchPlan(BaseModel):
    title: str = Field(description="Title of the research")
    objective: str = Field(description="Main objective of the research")
    research_questions: list[str] = Field(min_length=3, max_length=8)
    suggested_sections: list[str] = Field(min_length=3)
    assumptions: list[str]
