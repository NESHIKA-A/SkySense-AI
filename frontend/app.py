
import sys
from pathlib import Path

# Project root path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from backend.database import create_table
# Components
from frontend.components.sidebar import load_sidebar

# All application pages
from frontend.view import (
    home,
    live_weather,
    ai_forecast,
    alerts,
    analytics,
    city_comparison,
    reports,
    settings,
    weather_map
)

# Page configuration
st.set_page_config(
    page_title="SkySense AI",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Database
create_table()

# ==============================
# GLOBAL THEME SETTINGS
# ==============================

theme = st.session_state.get("theme", "Lavender")

theme_colors = {
    "Lavender": {
        "background": "#F8F5FF",
        "text": "#563B7D",
        "sidebar": "#EEE5FF",
        "card": "#FFFFFF",
        "border": "#DCCBFA"
    },

    "Light": {
        "background": "#FFFFFF",
        "text": "#563B7D",
        "sidebar": "#F0E9FF",
        "card": "#F7F3FF",
        "border": "#DCCBFA"
    },

    "Dark": {
        "background": "#151020",
        "text": "#F3EFFF",
        "sidebar": "#211A35",
        "card": "#2B2140",
        "border": "#514267"
    }
}

colors = theme_colors.get(theme, theme_colors["Lavender"])

# ==============================
# APPLY GLOBAL CSS
# ==============================

st.markdown(f"""
<style>

.stApp {{
    background-color: {colors["background"]};
    color: {colors["text"]};
}}

.main .block-container {{
    padding-top: 2rem;
    padding-bottom: 2rem;
}}

h1, h2, h3, h4, p, label {{
    color: {colors["text"]};
}}

[data-testid="stSidebar"] {{
    background-color: {colors["sidebar"]};
}}

[data-testid="stMetric"] {{
    background-color: {colors["card"]};
    border: 1px solid {colors["border"]};
    padding: 15px;
    border-radius: 15px;
}}

[data-testid="stDataFrame"] {{
    border: 1px solid {colors["border"]};
    border-radius: 12px;
}}

.stSelectbox label,
.stMultiSelect label,
.stTextInput label {{
    color: {colors["text"]};
}}

</style>
""", unsafe_allow_html=True)

# ==============================
# SIDEBAR NAVIGATION
# ==============================

selected_page = load_sidebar()

# ==============================
# PAGE NAVIGATION
# ==============================

pages = {
    "Home": home,
    "Live Weather": live_weather,
    "AI Forecast": ai_forecast,
    "Alerts": alerts,
    "Analytics": analytics,
    "City Comparison": city_comparison,
    "Reports": reports,
    "Settings": settings,
    "Weather Map": weather_map
}

# ==============================
# DISPLAY SELECTED PAGE
# ==============================

if selected_page in pages:
    pages[selected_page].render()

else:
    st.warning("Please select a page from the sidebar.")
