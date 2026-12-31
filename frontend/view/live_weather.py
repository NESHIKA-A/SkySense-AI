
import streamlit as st
from backend.weather_api import get_current_weather


def render():

    st.markdown("""
    <style>
    .weather-hero {
        background: linear-gradient(120deg, #E8DDFF, #D7C4FA, #CBB4F4);
        padding: 38px;
        border-radius: 25px;
        margin-bottom: 28px;
        border: 1px solid #E5D8FA;
        box-shadow: 0 8px 25px rgba(112, 80, 160, 0.08);
    }

    .weather-hero h1 {
        color: #563B7D;
        font-size: 38px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .weather-hero p {
        color: #765F95;
        font-size: 16px;
    }

    .weather-card {
        background: linear-gradient(145deg, #FFFFFF, #F8F3FF);
        border: 1px solid #E9DFFA;
        padding: 25px;
        border-radius: 20px;
        margin-bottom: 18px;
        box-shadow: 0 5px 18px rgba(112, 80, 160, 0.06);
    }

    .weather-card h2 {
        color: #563B7D;
        font-size: 25px;
    }

    .temperature {
        color: #8965C5;
        font-size: 55px;
        font-weight: 800;
        margin: 5px 0;
    }

    .condition {
        color: #806A9F;
        font-size: 18px;
        text-transform: capitalize;
    }

    .weather-label {
        color: #8A78A5;
        font-size: 13px;
        font-weight: 600;
    }

    .weather-value {
        color: #563B7D;
        font-size: 24px;
        font-weight: 750;
    }

    .weather-footer {
        text-align: center;
        color: #9987B2;
        padding: 20px;
        font-size: 13px;
    }

    div.stButton > button {
        background: linear-gradient(100deg, #9874D1, #7651B5);
        color: white;
        border: none;
        border-radius: 12px;
        font-weight: 700;
        padding: 12px;
    }

    div.stButton > button:hover {
        background: #68449F;
        color: white;
        border: none;
    }
    </style>
    """, unsafe_allow_html=True)

    # HERO SECTION
    st.markdown("""
    <div class="weather-hero">
        <h1>🌦️ Live Weather Intelligence</h1>
        <p>
            Explore real-time weather conditions, atmospheric
            information and climate insights around the world.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # SEARCH SECTION
    st.markdown("### 📍 Explore Your City")

    city = st.text_input(
        "Enter City Name",
        placeholder="Example: Chennai, Coimbatore, Bangalore",
        key="live_weather_city"
    )

    search = st.button(
        "🔍 Get Live Weather",
        width="stretch"
    )

    if search:

        if not city.strip():
            st.warning("Please enter a city name.")

        else:
            with st.spinner("Fetching live weather information..."):

                weather = get_current_weather(city.strip())

            if weather and "error" not in weather:

                st.session_state["live_weather_data"] = weather

            else:
                st.session_state.pop("live_weather_data", None)

                error = weather.get("error", "Weather data unavailable.") if weather else "Weather data unavailable."

                st.error(error)

    # DISPLAY WEATHER
    weather = st.session_state.get("live_weather_data")

    if weather:

        temperature = weather["temperature"]
        feels_like = weather["feels_like"]
        humidity = weather["humidity"]
        wind = weather["wind_speed"] * 3.6
        pressure = weather["pressure"]
        condition = weather["description"].title()
        icon = weather["icon"]

        st.markdown("---")

        st.markdown(f"""
        <div class="weather-card">
            <div class="weather-label">CURRENT WEATHER</div>
            <h2>📍 {weather["city"]}, {weather["country"]}</h2>
            <img src="https://openweathermap.org/img/wn/{icon}@2x.png"
                 width="100">
            <div class="temperature">{temperature:.1f}°C</div>
            <div class="condition">{condition}</div>
            <p style="color:#9987B2;">
                Feels like {feels_like:.1f}°C
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### ✨ Atmospheric Details")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("💧 Humidity", f"{humidity}%")
            st.metric("💨 Wind Speed", f"{wind:.1f} km/h")

        with col2:
            st.metric("🌡️ Feels Like", f"{feels_like:.1f}°C")
            st.metric("🌀 Pressure", f"{pressure} hPa")

        st.success("Live weather information loaded successfully!")

    else:
        st.info(
            "Enter a city name above to explore its current weather."
        )

    st.markdown("---")

    st.markdown("""
    <div class="weather-footer">
        ✦ Powered by SkySense AI | Intelligent Weather Experience
    </div>
    """, unsafe_allow_html=True)
