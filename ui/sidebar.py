import streamlit as st
from ui.session import clear_conversation

def render_sidebar(logo):
    with st.sidebar:
        if logo: st.image(logo, width=70)
        st.markdown("# TuniGuide")
        st.caption("A friendly AI guide to Tunisia")
        st.divider()
        st.markdown("### Display mode")
        st.radio("Choose how answers are shown", ["Friendly", "Developer"], key="display_mode", label_visibility="collapsed")
        if st.session_state.display_mode == "Friendly":
            st.caption("Clear answers with the sources that support them.")
        else:
            st.caption("Full agent trace, SQL, observations and sources.")
        st.divider()
        st.markdown("### What I can help with")
        st.markdown("- Historical sites and heritage\n- Tourism statistics\n- Current events and travel research")
        st.divider()
        st.markdown("### Conversation")
        st.caption(f"{len(st.session_state.messages)} messages in this session")
        if st.button("Clear conversation", use_container_width=True):
            clear_conversation(); st.rerun()
        st.caption("TuniGuide Agentic AI")
