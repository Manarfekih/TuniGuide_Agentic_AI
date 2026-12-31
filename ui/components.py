import streamlit as st
from ui.session import is_developer_mode

def _render_sources(results):
    shown = False
    for observation in results:
        sources = observation.get("sources", [])
        for source in sources:
            shown = True
            if isinstance(source, dict) and source.get("url"):
                st.markdown(f"- [{source.get('title', 'Web source')}]({source['url']})")
            elif isinstance(source, dict):
                st.markdown(f"- `{source.get('source', 'Unknown source')}`")
            else:
                st.markdown(f"- `{source}`")
    if not shown: st.caption("No source details were returned.")

def render_sources_and_trace(trace, results):
    if not is_developer_mode():
        with st.expander("Where this answer came from"):
            _render_sources(results)
        return
    with st.expander("Developer details", expanded=True):
        st.markdown("**Agent execution trace**")
        if trace:
            for index, line in enumerate(trace, 1): st.caption(f"{index}. {line}")
        else: st.caption("No execution trace available.")
        st.divider()
        st.markdown("**Agent observations**")
        for observation in results:
            with st.container(border=True):
                st.markdown(f"**{observation.get('agent', 'Agent').title()} agent**")
                if observation.get("error"): st.warning(observation["error"])
                if observation.get("sql"): st.code(observation["sql"], language="sql")
                if observation.get("rows"): st.dataframe(observation["rows"], use_container_width=True, hide_index=True)
                if observation.get("sources"):
                    st.markdown("**Sources**"); _render_sources([observation])

def render_message(item):
    with st.chat_message(
        item["role"],
        avatar="\U0001F9ED" if item["role"] == "assistant" else "\U0001F464",
    ):
        st.markdown(item.get("content", ""))
        if item.get("trace") or item.get("results"):
            render_sources_and_trace(item.get("trace", []), item.get("results", []))
