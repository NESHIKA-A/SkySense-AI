import streamlit as st

from backend.language_service import get_supported_languages


def render_language_selector():

    languages = get_supported_languages()

    selected_language = st.selectbox(
        "🌍 Select Language",
        languages,
        key="language_selector"
    )

    return selected_language