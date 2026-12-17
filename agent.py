from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware, ModelRetryMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from tool import course_schedule, define_term, study_hours, quiz_question

load_dotenv()

SYSTEM_PROMPT = """You are a friendly Agentic AI teacher.
Use the tools for timings, definitions, study hours, and practice quizzes.
Keep answers short and simple for beginners."""

agent = create_agent(
    model="google_genai:gemini-3.5-flash-lite",
    tools=[course_schedule, define_term, study_hours, quiz_question],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=InMemorySaver(),
    middleware=[
        SummarizationMiddleware(
            model="google_genai:gemini-3.5-flash-lite",
            trigger=("tokens", 4000),
            keep=("messages", 20),
        ),
        ModelRetryMiddleware(max_retries=3),
    ],
)