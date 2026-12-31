import streamlit as st
from ui.session import set_pending_question

def render_hero(logo):
    if logo:
        st.image(logo, width=72)
    st.markdown("""<div class=\"hero\"><div class=\"hero-tag\">YOUR AI-POWERED TUNISIA GUIDE</div><h1>Ahla w sahla in Tunisia!</h1><p>Discover heritage, places, culture and current events with one helpful travel assistant.</p><div class=\"hero-footer\">History &nbsp; · &nbsp; Culture &nbsp; · &nbsp; Travel &nbsp; · &nbsp; Tunisia</div></div>""", unsafe_allow_html=True)

def render_agents():
    st.markdown('<div class=\"section-title\">Your research team</div>', unsafe_allow_html=True)
    cards = [("01", "Heritage Explorer", "Researches UNESCO documents and historical sites."), ("02", "Tourism Insights", "Answers questions using structured tourism data."), ("03", "Travel Researcher", "Finds recent information and cultural events.")]
    for column, (number, name, description) in zip(st.columns(3), cards):
        with column:
            st.markdown(f'<div class=\"agent-card\"><div class=\"agent-icon\">{number}</div><div class=\"agent-name\">{name}</div><div class=\"agent-description\">{description}</div></div>', unsafe_allow_html=True)

def render_home(logo):
    render_hero(logo)
    render_agents()
    if not st.session_state.messages:
        st.markdown('<div class=\"welcome-box\"><h3>Welcome to TuniGuide</h3><p>Ask about Tunisian heritage, destinations, tourism statistics or recent events. The right research agents will work together behind the scenes.</p></div>', unsafe_allow_html=True)
        st.markdown("### Start with a question")
        examples = ["Tell me about the heritage of Carthage.", "How many visitors did Carthage receive?", "What are the latest cultural events in Djerba?"]
        for column, question in zip(st.columns(3), examples):
            with column:
                if st.button(question, use_container_width=True):
                    set_pending_question(question)
                    st.rerun()
