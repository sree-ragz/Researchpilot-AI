from app.llm.gemini import generate_structured
from app.schemas.research import ResearchPlan

PLANNER_SYSTEM_PROMPT = """You are an expert research planning assistant.
Convert the given research topic into a structured research plan.
Identify important research questions. Focus on market overview,
current trends, major players, challenges, opportunities, future outlook.
Do not answer questions; only prepare plan."""


def create_research_plan(topic: str, audience: str = "General audience") -> ResearchPlan:
    return generate_structured(
        system=PLANNER_SYSTEM_PROMPT,
        user=f"Research Topic: {topic}\nTarget Audience: {audience}",
        schema=ResearchPlan,
    )
