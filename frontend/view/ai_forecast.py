
import streamlit as st
from backend.weather_api import get_current_weather
from backend.ai_engine import analyze_weather


def render():

    st.markdown("""
    <style>
    .forecast-hero {
        background: linear-gradient(120deg,#E9DDFF,#DCCBFA);
        padding: 35px;
        border-radius: 24px;
        margin-bottom: 25px;
    }

    .forecast-hero h1 {
        color: #563B7D;
        font-size: 36px;
    }

    .forecast-hero p {
        color: #765F95;
        font-size: 16px;
    }

    .forecast-panel {
        background: white;
        padding: 25px;
        border-radius: 20px;
        border: 1px solid #E9DFFA;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="forecast-hero">
        <h1>🤖 AI Weather Forecast</h1>
        <p>Smart weather insights powered by SkySense AI.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🌍 Live Weather Analysis")

    city = st.text_input(
        "Enter City Name",
        value=st.session_state.get("default_city", "Coimbatore"),
        key="ai_forecast_city"
    )

    if st.button("✨ Generate AI Forecast", width="stretch"):

        if not city.strip():
            st.error("Please enter a city name.")

        else:
            with st.spinner("Fetching live weather and generating insights..."):

                weather = get_current_weather(city.strip())

                if "error" in weather:
                    st.error(weather["error"])

                else:

                    result = analyze_weather(
                        weather["temperature"],
                        weather["humidity"],
                        weather["wind_speed"] * 3.6
                    )

                    st.session_state["ai_forecast_result"] = result
                    st.session_state["ai_forecast_weather"] = weather

    # ==============================
    # DISPLAY RESULTS
    # ==============================

    if "ai_forecast_result" in st.session_state:

        result = st.session_state["ai_forecast_result"]
        weather = st.session_state["ai_forecast_weather"]

        st.markdown("### 📊 Live Weather Conditions")

        st.caption(f"📍 {weather['city']}, {weather['country']}")

        col1, col2, col3 = st.columns(3)

        col1.metric("🌡️ Temperature", f"{result['temperature']} °C")
        col2.metric("💧 Humidity", f"{result['humidity']}%")
        col3.metric("💨 Wind Speed", f"{result['wind_speed']:.1f} km/h")

        st.markdown("""
        <div class="forecast-panel">
            <h3 style="color:#7652A8;">✨ AI Weather Insights</h3>
        </div>
        """, unsafe_allow_html=True)

        st.success("🤖 AI Recommendation")

        st.write(result["recommendation"])

        st.info(
            f"Feels Like: {weather['feels_like']} °C | "
            f"Pressure: {weather['pressure']} hPa"
        )

    st.markdown("---")

    st.caption("SkySense AI | Intelligent Weather Forecasting")
