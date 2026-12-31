
import streamlit as st

from graph.workflow import ask_agentic_system

from ui.components import (
    render_message,
    render_sources_and_trace
)

from ui.session import (
    get_conversation_history,
    get_pending_question
)


# ==================================================
# 1. DISPLAY CONVERSATION HISTORY
# ==================================================

def render_chat_history():

    for item in st.session_state.messages:

        render_message(item)


# ==================================================
# 2. PROCESS USER QUESTION
# ==================================================

def process_question(question):

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user", avatar="👤"):
        st.markdown(question)

    # Get previous conversation context
    history = get_conversation_history()

    # Generate assistant response
    with st.chat_message("assistant", avatar="🧭"):

        with st.spinner(
            "Exploring Tunisia for you... 🌴"
        ):

            try:

                result = ask_agentic_system(
                    question,
                    history
                )

                answer = result.get(
                    "answer",
                    "No answer was produced."
                )

                trace = result.get("trace", [])
                results = result.get("results", [])

                # Display answer
                st.markdown(answer)

                # Display execution details
                render_sources_and_trace(
                    trace,
                    results
                )

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "trace": trace,
                    "results": results
                })

            except Exception as exc:

                error_message = f"Application error: {exc}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })


# ==================================================
# 3. CHAT INPUT
# ==================================================

def render_chat():

    # Display previous messages
    render_chat_history()

    # Receive new question
    question = st.chat_input(
        "Ask me about Tunisia... 🇹🇳"
    )

    # Check suggested questions
    pending_question = get_pending_question()

    if pending_question:
        question = pending_question

    # Process question
    if question:
        process_question(question)
