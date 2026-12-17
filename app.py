import uuid
import streamlit as st
from agent import agent
from planner import create_study_plan

st.set_page_config(
    page_title="Student Helper AI",
    page_icon="🎓",
    layout="wide",
)

if "thread_id" not in st.session_state:
    st.session_state.thread_id = f"student-{uuid.uuid4().hex[:6]}"
if "messages" not in st.session_state:
    st.session_state.messages = []

def stream_agent_reply(user_text: str):
    config = {"configurable": {"thread_id": st.session_state.thread_id}}
    for chunk in agent.stream(
        {"messages": [{"role": "user", "content": user_text}]},
        config,
        stream_mode="messages",
        version="v2",
    ):
        if chunk["type"] == "messages":
            token, metadata = chunk["data"]
            if metadata.get("langgraph_node") == "model":
                for block in token.content_blocks:
                    if block["type"] == "text":
                        yield block["text"]

with st.sidebar:
    st.header("📅 Study Plan Generator")
    st.caption("Generates a structured Pydantic StudyPlan")

    plan_topic = st.text_input("Topic / Goal", value="LangChain basics")
    hours_per_topic = st.number_input("Hours per topic", min_value=0.5, max_value=10.0, value=1.5, step=0.5)

    if st.button("Generate Plan", type="primary", use_container_width=True):
        with st.spinner("Creating structured study plan..."):
            prompt = f"Plan {plan_topic}, {hours_per_topic} hours per topic"
            plan = create_study_plan(prompt)

            st.success(f"Total Study Time: **{plan.total_hours} hours**")
            st.markdown("**Topics in Order:**")
            for idx, topic in enumerate(plan.topics, 1):
                st.markdown(f"{idx}. {topic}")
            st.info(f"💡 **Tip:** {plan.tip}")

    st.divider()
    st.caption(f"Session ID: `{st.session_state.thread_id}`")
    if st.button("🗑️ Clear Chat & Reset Memory", use_container_width=True):
        st.session_state.messages = []
        st.session_state.thread_id = f"student-{uuid.uuid4().hex[:6]}"
        st.rerun()

st.title("🎓 Student Helper Agent")
st.caption("Ask about class schedules, AI definitions, study hours, or practice quizzes.")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask anything (e.g., When is the LangChain class? Give me a quiz on agent)"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        full_response = st.write_stream(stream_agent_reply(prompt))

    st.session_state.messages.append({"role": "assistant", "content": full_response})