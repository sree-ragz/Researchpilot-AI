from app.agents_planner import create_research_plan

plan = create_research_plan("Electric vehicle market in India")
print(plan.model_dump_json(indent=2))
