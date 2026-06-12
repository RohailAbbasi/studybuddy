"""Streamlit UI for AI Study Buddy Agent."""

from __future__ import annotations

import uuid

import streamlit as st
from dotenv import load_dotenv

from agent import build_graph

load_dotenv()

st.set_page_config(page_title="AI Study Buddy Agent", page_icon="📚", layout="centered")

st.title("📚 AI Study Buddy Agent")
st.caption("LangGraph project: explains a topic, quizzes you, and retries if your answer is wrong.")

with st.sidebar:
    st.header("Session Settings")
    difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate"], index=0)
    max_attempts = st.slider("Max quiz attempts", min_value=1, max_value=3, value=2)
    if st.button("New Session"):
        st.session_state.clear()
        st.rerun()

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())
if "graph" not in st.session_state:
    st.session_state.graph = build_graph()
if "agent_state" not in st.session_state:
    st.session_state.agent_state = {}

config = {"configurable": {"thread_id": st.session_state.thread_id}}

topic = st.text_input(
    "Enter a topic you want to study",
    placeholder="Example: SQL Injection, Binary Search, 12 / 3, Photosynthesis",
)

col1, col2 = st.columns(2)
with col1:
    start_clicked = st.button("Start Learning", type="primary")
with col2:
    demo_clicked = st.button("Use Demo Topic")

if demo_clicked:
    topic = "SQL Injection"
    start_clicked = True

if start_clicked:
    initial_state = {
        "topic": topic,
        "difficulty": difficulty,
        "attempt_count": 0,
        "max_attempts": max_attempts,
        "needs_answer": False,
    }
    with st.spinner("Agent is preparing your explanation and quiz..."):
        st.session_state.agent_state = st.session_state.graph.invoke(initial_state, config=config)

state = st.session_state.agent_state

if state.get("explanation"):
    st.subheader("1. Explanation")
    st.markdown(state["explanation"])

if state.get("tool_result"):
    st.subheader("2. Tool Use")
    st.info(state["tool_result"])

if state.get("quiz") and state.get("needs_answer"):
    quiz = state["quiz"]
    st.subheader("3. Quiz")
    st.markdown(f"**Question:** {quiz.get('question')}")
    for option in quiz.get("options", []):
        st.write(option)

    with st.form("answer_form", clear_on_submit=True):
        answer = st.text_input("Your answer", placeholder="Example: A or your own words")
        submitted = st.form_submit_button("Submit Answer")

    if submitted:
        if not answer.strip():
            st.warning("Please write an answer first.")
        else:
            next_state = dict(state)
            next_state["user_answer"] = answer.strip()
            next_state["needs_answer"] = False
            with st.spinner("Agent is checking your answer..."):
                st.session_state.agent_state = st.session_state.graph.invoke(next_state, config=config)
            st.rerun()

if state.get("evaluation"):
    st.subheader("Feedback")
    evaluation = state["evaluation"]
    if evaluation.get("is_correct"):
        st.success(evaluation.get("feedback"))
    else:
        st.error(evaluation.get("feedback"))
        st.write(f"Attempt: {state.get('attempt_count', 0)} / {state.get('max_attempts', max_attempts)}")

if state.get("final_summary"):
    st.subheader("Final Result")
    st.markdown(state["final_summary"])

st.divider()
st.caption("Workflow: Validate Topic → Explain → Tool Use → Generate Quiz → Evaluate → Retry Loop or Final Summary")
