
import streamlit as st
from frontend.components.translations import t


def load_sidebar():

    st.sidebar.markdown("""
    <div style="text-align:center; padding:15px 5px;">
        <div style="font-size:35px;">☁️</div>
        <h2 style="color:#A889DC;">SkySense AI</h2>
        <p style="font-size:12px;">Intelligent Weather Platform</p>
    </div>
    """, unsafe_allow_html=True)

    page_keys = [
        "Home",
        "Live Weather",
        "AI Forecast",
        "Alerts",
        "Analytics",
        "City Comparison",
        "Reports",
        "Settings",
        "Weather Map"
    ]

    selected_page = st.sidebar.radio(
        t("navigation") if "navigation" in
        __import__("frontend.components.translations",
        fromlist=["TRANSLATIONS"]).TRANSLATIONS.get(
            st.session_state.get("language", "English"), {}
        ) else "Navigation",
        page_keys,
        format_func=lambda page: t({
            "Home": "home",
            "Live Weather": "live_weather",
            "AI Forecast": "ai_forecast",
            "Alerts": "alerts",
            "Analytics": "analytics",
            "City Comparison": "city_comparison",
            "Reports": "reports",
            "Settings": "settings",
            "Weather Map": "weather_map"
        }[page]),
        key="sidebar_navigation"
    )

    return selected_page
