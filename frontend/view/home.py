
import streamlit as st
from backend.weather_api import get_current_weather


def render():

    # ==============================
    # DYNAMIC THEME SETTINGS
    # ==============================

    theme = st.session_state.get("theme", "Lavender")

    theme_colors = {
        "Lavender": {
            "background": "#F8F6FF",
            "card": "#FFFFFF",
            "text": "#563B7D",
            "secondary": "#806A9F",
            "hero": "linear-gradient(125deg,#E8DDFF,#D8C6FF,#F0E9FF)",
            "border": "#E4D7FA"
        },

        "Light": {
            "background": "#FFFFFF",
            "card": "#F7F3FF",
            "text": "#563B7D",
            "secondary": "#806A9F",
            "hero": "linear-gradient(125deg,#E8DDFF,#D8C6FF,#F0E9FF)",
            "border": "#DCCBFA"
        },

        "Dark": {
            "background": "#151020",
            "card": "#211A35",
            "text": "#F3EFFF",
            "secondary": "#C7B5E8",
            "hero": "linear-gradient(125deg,#302047,#211A35,#3B2854)",
            "border": "#514267"
        }
    }

    colors = theme_colors.get(theme, theme_colors["Lavender"])

    # ==============================
    # PAGE STYLING
    # ==============================

    st.markdown("""
    <style>

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 1450px;
    }

    .hero-section {
        padding: 65px 45px;
        border-radius: 28px;
        margin-bottom: 30px;
        box-shadow: 0 12px 35px rgba(135,105,190,0.12);
    }

    .hero-badge {
        display: inline-block;
        background: rgba(255,255,255,0.75);
        color: #7653A8;
        padding: 9px 18px;
        border-radius: 30px;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
    }

    .hero-title {
        font-size: 48px;
        font-weight: 800;
        line-height: 1.2;
        margin-top: 22px;
    }

    .hero-title span {
        color: #9670D0;
    }

    .hero-description {
        font-size: 17px;
        line-height: 1.8;
        max-width: 650px;
    }

    .hero-icon {
        font-size: 100px;
        text-align: center;
    }

    .section-title {
        font-size: 26px;
        font-weight: 750;
        margin-top: 35px;
    }

    .section-subtitle {
        font-size: 14px;
        margin-bottom: 22px;
    }

    .feature-card {
        padding: 25px;
        border-radius: 20px;
        min-height: 190px;
        box-shadow: 0 5px 20px rgba(100,70,140,0.05);
        margin-bottom: 15px;
        transition: 0.3s ease;
    }

    .feature-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 12px 30px rgba(130,95,180,0.14);
        border-color: #C7A9F4;
    }

    .feature-icon {
        font-size: 34px;
        margin-bottom: 12px;
    }

    .feature-card h3 {
        font-size: 18px;
        margin-bottom: 10px;
    }

    .feature-card p {
        font-size: 13px;
        line-height: 1.7;
    }

    .insight-box {
        border-radius: 22px;
        padding: 28px;
        margin-top: 25px;
    }

    .insight-box p {
        line-height: 1.8;
    }

    .search-heading {
        font-size: 19px;
        font-weight: 700;
        margin-bottom: 10px;
    }

    .result-card {
        border-radius: 22px;
        padding: 25px;
        margin-top: 20px;
        box-shadow: 0 8px 25px rgba(135,105,190,0.09);
    }

    .result-temperature {
        font-size: 48px;
        font-weight: 800;
    }

    .result-description {
        font-size: 18px;
        text-transform: capitalize;
    }

    .footer-box {
        text-align: center;
        padding: 25px;
        margin-top: 35px;
        border-top: 1px solid;
        font-size: 13px;
    }

    div.stButton > button {
        background: linear-gradient(100deg,#9875D0,#B69AE9);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 25px;
        font-weight: 600;
    }

    div.stButton > button:hover {
        background: #7955B5;
        color: white;
        border: none;
    }

    @media(max-width:768px) {
        .hero-title {
            font-size: 32px;
        }

        .hero-section {
            padding: 35px 22px;
        }

        .hero-icon {
            font-size: 65px;
        }
    }

    </style>
    """, unsafe_allow_html=True)

    # ==============================
    # APPLY SELECTED THEME
    # ==============================

    st.markdown(f"""
    <style>

    .stApp {{
        background: {colors["background"]} !important;
    }}

    .hero-section {{
        background: {colors["hero"]} !important;
    }}

    .hero-title {{
        color: {colors["text"]} !important;
    }}

    .hero-title span {{
        color: #C7A9F5 !important;
    }}

    .hero-description,
    .section-subtitle,
    .search-heading {{
        color: {colors["secondary"]} !important;
    }}

    .section-title {{
        color: {colors["text"]} !important;
    }}

    .feature-card,
    .result-card,
    .insight-box {{
        background: {colors["card"]} !important;
        border: 1px solid {colors["border"]} !important;
    }}

    .feature-card h3,
    .insight-box h3,
    .result-card h2 {{
        color: {colors["text"]} !important;
    }}

    .feature-card p,
    .insight-box p,
    .result-description {{
        color: {colors["secondary"]} !important;
    }}

    .result-temperature {{
        color: #C7A9F5 !important;
    }}

    .result-card p {{
        color: {colors["secondary"]} !important;
    }}

    .footer-box {{
        color: {colors["secondary"]} !important;
        border-color: {colors["border"]} !important;
    }}

    div[data-testid="stMetric"] {{
        background: {colors["card"]} !important;
        border: 1px solid {colors["border"]} !important;
        border-radius: 15px;
    }}

    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
        color: {colors["text"]} !important;
    }}

    </style>
    """, unsafe_allow_html=True)

    # ==============================
    # TOP BRAND BAR
    # ==============================

    st.html(f"""
    <div style="
        display:flex;
        justify-content:space-between;
        align-items:center;
        padding:10px 5px 25px 5px;
        flex-wrap:wrap;
        gap:12px;
    ">
        <div style="font-size:25px;font-weight:800;color:{colors["text"]};">
            ☁️ SkySense <span style="color:#A889DC;">AI</span>
        </div>

        <div style="
            background:{colors["card"]};
            color:{colors["text"]};
            border:1px solid {colors["border"]};
            padding:10px 18px;
            border-radius:30px;
            font-size:12px;
            font-weight:600;
        ">
            ✦ INTELLIGENT WEATHER PLATFORM
        </div>
    </div>
    """)

    # ==============================
    # HERO SECTION
    # ==============================

    st.html("""
    <div class="hero-section">
        <div class="hero-badge">
            ✦ NEXT GENERATION WEATHER INTELLIGENCE
        </div>

        <div class="hero-title">
            Beyond The Sky.<br>
            <span>Beyond The Forecast.</span>
        </div>

        <div class="hero-description">
            Experience smarter weather insights with AI-powered
            forecasting, real-time weather monitoring and intelligent
            environmental analytics.
        </div>

        <div class="hero-icon">🌤️</div>
    </div>
    """)

    # ==============================
    # CITY SEARCH
    # ==============================

    st.html("""
    <div class="search-heading">
        📍 Explore Weather Around You
    </div>
    """)

    col1, col2 = st.columns([4, 1])

    with col1:
        city = st.text_input(
            "Search City",
            placeholder="Enter your city name...",
            label_visibility="collapsed",
            key="home_city_search"
        )

    with col2:
        search = st.button(
            "Search City →",
            width="stretch",
            key="home_search_button"
        )

    if search:

        if not city.strip():
            st.warning("Please enter a city name.")
            st.session_state.pop("home_weather_data", None)

        else:
            with st.spinner("Searching live weather..."):

                weather = get_current_weather(city.strip())

            if weather and "error" not in weather:
                st.session_state["home_weather_data"] = weather

            else:
                st.session_state.pop("home_weather_data", None)
                error = (
                    weather.get("error", "Weather data unavailable.")
                    if weather else "Weather data unavailable."
                )
                st.error(error)

    # ==============================
    # WEATHER RESULT
    # ==============================

    weather = st.session_state.get("home_weather_data")

    if weather:

        st.markdown("### ✨ Current Weather")

        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown(f"""
            <div class="result-card">
                <h2>📍 {weather["city"]}, {weather["country"]}</h2>
                <div class="result-temperature">
                    {weather["temperature"]:.1f}°C
                </div>
                <div class="result-description">
                    {weather["description"].title()}
                </div>
                <p>
                    Feels like {weather["feels_like"]:.1f}°C
                </p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="result-card" style="text-align:center;">
                <div style="font-size:45px;">🌤️</div>
                <h3 style="color:{colors["text"]};">Live Updates</h3>
                <p style="color:{colors["secondary"]};">
                    Current weather information powered by OpenWeather.
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("#### Atmospheric Details")

        c1, c2, c3 = st.columns(3)

        c1.metric("💧 Humidity", f'{weather["humidity"]}%')

        c2.metric(
            "💨 Wind Speed",
            f'{weather["wind_speed"] * 3.6:.1f} km/h'
        )

        c3.metric("🌀 Pressure", f'{weather["pressure"]} hPa')

    # ==============================
    # FEATURES SECTION
    # ==============================

    st.html("""
    <div class="section-title">
        Explore SkySense AI
    </div>

    <div class="section-subtitle">
        Everything you need to understand the atmosphere.
    </div>
    """)

    features = [
        ("🌦️", "Live Weather",
         "Monitor temperature, humidity, wind speed and atmospheric conditions."),

        ("🤖", "AI Forecast",
         "Explore intelligent weather predictions and future weather patterns."),

        ("📊", "Weather Analytics",
         "Understand weather trends through interactive charts and insights."),

        ("🌍", "City Comparison",
         "Compare weather conditions across multiple cities."),

        ("🗺️", "Interactive Map",
         "Explore geographical locations through a weather map."),

        ("🔔", "Smart Alerts",
         "Stay informed about important weather changes and extreme conditions.")
    ]

    for start in range(0, len(features), 3):

        columns = st.columns(3)

        for column, feature in zip(columns, features[start:start + 3]):

            with column:
                st.html(f"""
                <div class="feature-card">
                    <div class="feature-icon">{feature[0]}</div>
                    <h3>{feature[1]}</h3>
                    <p>{feature[2]}</p>
                </div>
                """)

    # ==============================
    # AI INSIGHT
    # ==============================

    st.html("""
    <div class="insight-box">
        <h3>✨ Discover Intelligent Weather</h3>
        <p>
            SkySense AI brings weather information, predictive
            intelligence and data visualization together in one
            modern platform. Explore the sky with a smarter perspective.
        </p>
    </div>
    """)

    # ==============================
    # FOOTER
    # ==============================

    st.html(f"""
    <div class="footer-box">
        ☁️ <b>SkySense AI</b><br><br>
        Beyond The Sky. Beyond The Forecast.<br><br>
        © 2026 SkySense AI | Intelligent Weather Platform
    </div>
    """)
