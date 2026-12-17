from langchain.tools import tool

SCHEDULE = {
    "python": "Mon & Wed, 7-9 PM",
    "langchain": "Sat, 3-6 PM"
}

GLOSSARY = {
    "agent": "An LLM that uses tools in a loop",
    "tool": "A function the model can call"
}

QUIZ_BANK = {
    "agent": "Q: What does an AI agent do in a loop? A) Only translates text B) Thinks, calls tools, and repeats until done",
    "tool": "Q: How does LangChain know what a Python tool does? A) From its type hints and docstring B) By guessing its name",
    "memory": "Q: Which parameter keeps separate chat histories for different users? A) thread_id B) system_prompt"
}

@tool
def course_schedule(course: str) -> str:
    """Get the class timing for a course, e.g. 'python'."""
    return SCHEDULE.get(course.lower(), "Course not found")

@tool
def define_term(term: str) -> str:
    """Explain an AI term in one simple line."""
    return GLOSSARY.get(term.lower(), "Not in glossary")

@tool
def study_hours(topics: int, hours_per_topic: float) -> str:
    """Estimate total study hours for a plan."""
    return f"{topics * hours_per_topic} hours in total"

@tool
def quiz_question(topic: str) -> str:
    """Get a multiple-choice practice quiz question on an AI topic like 'agent', 'tool', or 'memory'."""
    return QUIZ_BANK.get(topic.lower(), "No quiz available for this topic yet.")