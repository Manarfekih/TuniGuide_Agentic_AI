import streamlit as st

def initialize_session():
    st.session_state.setdefault("messages", [])
    st.session_state.setdefault("pending_question", None)
    st.session_state.setdefault("display_mode", "Friendly")

def get_conversation_history():
    previous_messages = st.session_state.messages[:-1][-6:]
    return "\n".join(f"{m['role']}: {m['content']}" for m in previous_messages)

def clear_conversation():
    st.session_state.messages = []
    st.session_state.pending_question = None

def set_pending_question(question):
    st.session_state.pending_question = question

def get_pending_question():
    question = st.session_state.pending_question
    st.session_state.pending_question = None
    return question

def is_developer_mode():
    return st.session_state.get("display_mode") == "Developer"
