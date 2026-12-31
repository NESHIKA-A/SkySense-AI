
import streamlit as st


def render():

    # ==============================
    # DEFAULT SETTINGS
    # ==============================

    defaults = {
        "default_city": "Coimbatore",
        "temperature_unit": "Celsius (°C)",
        "language": "English",
        "notifications": True,
        "severe_alerts": True,
        "theme": "Lavender"
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    # ==============================
    # THEME COLORS
    # ==============================

    themes = {
        "Lavender": {
            "background": "#F8F6FF",
            "card": "#211A35",
            "text": "#F3EFFF",
            "accent": "#C7A9F5"
        },
        "Light": {
            "background": "#FFFFFF",
            "card": "#F0E9FF",
            "text": "#563B7D",
            "accent": "#8958BA"
        },
        "Dark": {
            "background": "#151020",
            "card": "#211A35",
            "text": "#F3EFFF",
            "accent": "#C7A9F5"
        }
    }

    selected_theme = themes[st.session_state.theme]

    # ==============================
    # DYNAMIC PAGE STYLING
    # ==============================

    st.markdown(f"""
    <style>

    .stApp {{
        background-color: {selected_theme["background"]};
    }}

    .settings-hero {{
        background: linear-gradient(120deg,#E9DDFF,#DCCBFA);
        padding: 35px;
        border-radius: 24px;
        margin-bottom: 25px;
    }}

    .settings-hero h1 {{
        color: #563B7D;
        font-size: 36px;
    }}

    .settings-hero p {{
        color: #765F95;
        font-size: 16px;
    }}

    .settings-card {{
        background: {selected_theme["card"]};
        color: {selected_theme["text"]};
        padding: 22px;
        border-radius: 18px;
        border: 1px solid {selected_theme["accent"]};
        margin-bottom: 18px;
    }}

    </style>
    """, unsafe_allow_html=True)

    # ==============================
    # HERO
    # ==============================

    st.markdown("""
    <div class="settings-hero">
        <h1>⚙️ Personalize Your Experience</h1>
        <p>Customize your SkySense AI dashboard and preferences.</p>
    </div>
    """, unsafe_allow_html=True)

    # ==============================
    # SETTINGS FORM
    # ==============================

    with st.form("settings_form"):

        st.markdown("### 🌍 General Settings")

        city = st.text_input(
            "Default City",
            value=st.session_state.default_city
        )

        unit = st.selectbox(
            "Temperature Unit",
            ["Celsius (°C)", "Fahrenheit (°F)"],
            index=["Celsius (°C)", "Fahrenheit (°F)"].index(
                st.session_state.temperature_unit
            )
        )

        language_options = [
            "English", "Tamil", "Hindi",
            "French", "Spanish", "German"
        ]

        language = st.selectbox(
            "Application Language",
            language_options,
            index=language_options.index(
                st.session_state.language
            )
        )

        st.markdown("---")
        st.markdown("### 🔔 Notification Preferences")

        notifications = st.toggle(
            "Enable Notifications",
            value=st.session_state.notifications
        )

        severe_alerts = st.toggle(
            "Severe Weather Alerts",
            value=st.session_state.severe_alerts
        )

        st.markdown("---")
        st.markdown("### 🎨 Appearance Settings")

        theme_options = ["Lavender", "Light", "Dark"]

        theme = st.selectbox(
            "Choose Dashboard Theme",
            theme_options,
            index=theme_options.index(
                st.session_state.theme
            )
        )

        save = st.form_submit_button(
            "💾 Save My Settings",
            width="stretch"
        )

    # ==============================
    # SAVE SETTINGS
    # ==============================

    if save:

        if not city.strip():

            st.error("Please enter a valid default city.")

        else:

            st.session_state.default_city = city.strip()
            st.session_state.temperature_unit = unit
            st.session_state.language = language
            st.session_state.notifications = notifications
            st.session_state.severe_alerts = severe_alerts
            st.session_state.theme = theme

            st.success(
                "✨ Your settings have been saved successfully!"
            )

            st.rerun()

    # ==============================
    # CURRENT PREFERENCES
    # ==============================

    st.markdown("---")
    st.markdown("### 📋 Current Preferences")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            f"📍 Default City\n\n{st.session_state.default_city}"
        )

    with col2:
        st.info(
            f"🌡️ Temperature\n\n{st.session_state.temperature_unit}"
        )

    with col3:
        st.info(
            f"🌍 Language\n\n{st.session_state.language}"
        )

    st.markdown("---")

    st.markdown("### 🎨 Active Dashboard Theme")

    st.success(
        f"Current Theme: {st.session_state.theme}"
    )

    st.caption(
        "SkySense AI | Smart Weather Personalization"
    )
