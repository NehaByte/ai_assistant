from __future__ import annotations

import streamlit as st

from ..logging_config import setup_logging
from ..config import get_settings
from ..services.assistant_service import AssistantService


@st.cache_resource
def get_service() -> AssistantService:
    setup_logging()
    return AssistantService()


def main() -> None:
    settings = get_settings()
    service = get_service()

    st.set_page_config(
        page_title=settings.app_name,
        page_icon=settings.app_icon,
        layout="centered",
    )

    st.title(f"{settings.app_icon} {settings.app_name}")
    st.caption("Ask Windows Server and infrastructure troubleshooting questions locally with Ollama.")

    user_input = st.text_area(
        "Ask your question",
        placeholder="Example: Why is my Windows Server CPU usage high?",
        height=120,
    )

    if st.button("Get answer", type="primary"):
        if not user_input.strip():
            st.warning("Please enter a question before submitting.")
            return

        with st.spinner("Thinking..."):
            try:
                answer = service.ask(user_input)
            except Exception as exc:
                st.error(str(exc))
            else:
                st.markdown("### Answer")
                st.write(answer)
