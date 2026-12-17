from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from tool import study_hours

load_dotenv()

class StudyPlan(BaseModel):
    topics: list[str] = Field(description="Topics in order")
    hours_per_topic: float
    total_hours: float
    tip: str = Field(description="One motivating tip")

planner = create_agent(
    model="google_genai:gemini-3.5-flash-lite",
    tools=[study_hours],
    system_prompt="You create short, actionable study plans.",
    response_format=StudyPlan,
)

def create_study_plan(prompt: str) -> StudyPlan:
    result = planner.invoke(
        {"messages": [{"role": "user", "content": prompt}]}
    )
    return result["structured_response"]