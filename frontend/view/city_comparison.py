
import streamlit as st
import pandas as pd
import plotly.express as px
from backend.weather_api import get_current_weather


def render():

    # ==============================
    # PAGE STYLING
    # ==============================

    st.markdown("""
    <style>
    .compare-hero {
        background: linear-gradient(120deg,#E9DDFF,#DCCBFA);
        padding: 35px;
        border-radius: 24px;
        margin-bottom: 25px;
    }

    .compare-hero h1 {
        color: #563B7D;
    }

    .compare-hero p {
        color: #765F95;
    }

    .compare-card {
        background: linear-gradient(120deg,#F0E9FF,#E9DDFF);
        padding: 22px;
        border-radius: 18px;
        border: 1px solid #DCCBFA;
        margin-bottom: 15px;
    }
    </style>

    <div class="compare-hero">
        <h1>🌍 City Comparison</h1>
        <p>Compare real-time weather conditions between Indian cities.</p>
    </div>
    """, unsafe_allow_html=True)

    # ==============================
    # CITY LIST
    # ==============================

    cities = [
        "Chennai",
        "Coimbatore",
        "Karur",
        "Bangalore",
        "Mumbai",
        "Delhi",
        "Hyderabad",
        "Kochi",
        "Madurai",
        "Kolkata",
        "Pune",
        "Jaipur",
        "Ahmedabad",
        "Lucknow",
        "Bhopal",
        "Visakhapatnam"
    ]

    # ==============================
    # CITY SELECTION
    # ==============================

    st.subheader("📍 Select Cities to Compare")

    col1, col2 = st.columns(2)

    with col1:

        city1 = st.selectbox(
            "Select First City",
            cities,
            index=0,
            key="compare_city1"
        )

    with col2:

        available_cities = [
            city for city in cities if city != city1
        ]

        city2 = st.selectbox(
            "Select Second City",
            available_cities,
            index=0,
            key="compare_city2"
        )

    st.markdown("---")

    # ==============================
    # FETCH LIVE WEATHER
    # ==============================

    st.subheader("🌤️ Live Weather Comparison")

    if st.button(
        "Compare Live Weather",
        width="stretch",
        key="compare_weather_button"
    ):

        with st.spinner("Fetching live weather for both cities..."):

            weather1 = get_current_weather(city1)
            weather2 = get_current_weather(city2)

            if "error" in weather1:

                st.error(f"{city1}: {weather1['error']}")
                st.session_state.pop("comparison_data", None)

            elif "error" in weather2:

                st.error(f"{city2}: {weather2['error']}")
                st.session_state.pop("comparison_data", None)

            else:

                st.session_state["comparison_data"] = {
                    "city1": city1,
                    "city2": city2,
                    "weather1": weather1,
                    "weather2": weather2
                }

    # ==============================
    # DISPLAY COMPARISON
    # ==============================

    result = st.session_state.get("comparison_data")

    if (
        result
        and result["city1"] == city1
        and result["city2"] == city2
    ):

        a = result["weather1"]
        b = result["weather2"]

        # ==============================
        # WEATHER CARDS
        # ==============================

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                f"""
                <div class="compare-card">
                    <h2 style="color:#563B7D;">🌤️ {a['city']}</h2>
                    <h1 style="color:#7652A5;">{a['temperature']}°C</h1>
                    <h3 style="color:#765F95;">
                        {a['description'].title()}
                    </h3>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.metric("Humidity", f"{a['humidity']}%")
            st.metric("Wind Speed", f"{a['wind_speed'] * 3.6:.1f} km/h")
            st.metric("Feels Like", f"{a['feels_like']}°C")
            st.metric("Pressure", f"{a['pressure']} hPa")

        with col2:

            st.markdown(
                f"""
                <div class="compare-card">
                    <h2 style="color:#563B7D;">🌤️ {b['city']}</h2>
                    <h1 style="color:#7652A5;">{b['temperature']}°C</h1>
                    <h3 style="color:#765F95;">
                        {b['description'].title()}
                    </h3>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.metric("Humidity", f"{b['humidity']}%")
            st.metric("Wind Speed", f"{b['wind_speed'] * 3.6:.1f} km/h")
            st.metric("Feels Like", f"{b['feels_like']}°C")
            st.metric("Pressure", f"{b['pressure']} hPa")

        # ==============================
        # COMPARISON CHARTS
        # ==============================

        st.markdown("---")

        st.subheader("📊 Weather Analytics")

        comparison_df = pd.DataFrame({
            "City": [city1, city2],
            "Temperature (°C)": [
                a["temperature"],
                b["temperature"]
            ],
            "Humidity (%)": [
                a["humidity"],
                b["humidity"]
            ],
            "Wind Speed (km/h)": [
                a["wind_speed"] * 3.6,
                b["wind_speed"] * 3.6
            ]
        })

        st.dataframe(
            comparison_df,
            hide_index=True,
            width="stretch"
        )

        # Temperature chart

        st.subheader("🌡️ Temperature Comparison")

        temp_df = pd.DataFrame({
            "City": [city1, city2],
            "Temperature": [
                a["temperature"],
                b["temperature"]
            ]
        })

        fig1 = px.bar(
            temp_df,
            x="City",
            y="Temperature",
            color="City",
            text_auto=".1f",
            title="Live Temperature",
            color_discrete_sequence=[
                "#9B72CF",
                "#D6B8F0"
            ]
        )

        fig1.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#563B7D",
            showlegend=False
        )

        st.plotly_chart(fig1, width="stretch")

        # Humidity chart

        st.subheader("💧 Humidity Comparison")

        humidity_df = pd.DataFrame({
            "City": [city1, city2],
            "Humidity": [
                a["humidity"],
                b["humidity"]
            ]
        })

        fig2 = px.bar(
            humidity_df,
            x="City",
            y="Humidity",
            color="City",
            text_auto=True,
            title="Live Humidity",
            color_discrete_sequence=[
                "#9B72CF",
                "#D6B8F0"
            ]
        )

        fig2.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#563B7D",
            showlegend=False
        )

        st.plotly_chart(fig2, width="stretch")

        # Wind chart

        st.subheader("💨 Wind Speed Comparison")

        wind_df = pd.DataFrame({
            "City": [city1, city2],
            "Wind Speed": [
                a["wind_speed"] * 3.6,
                b["wind_speed"] * 3.6
            ]
        })

        fig3 = px.bar(
            wind_df,
            x="City",
            y="Wind Speed",
            color="City",
            text_auto=".1f",
            title="Live Wind Speed (km/h)",
            color_discrete_sequence=[
                "#9B72CF",
                "#D6B8F0"
            ]
        )

        fig3.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#563B7D",
            showlegend=False
        )

        st.plotly_chart(fig3, width="stretch")

    else:

        st.info(
            "Select two cities and click Compare Live Weather "
            "to view real-time comparison."
        )

    # ==============================
    # FOOTER
    # ==============================

    st.caption(
        "SkySense AI | Real-Time Smart City Comparison"
    )
