import streamlit as st


def render_weather_cards(temperature, humidity, wind_speed, condition):

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="🌡️ Temperature",
            value=f"{temperature} °C"
        )

    with col2:
        st.metric(
            label="💧 Humidity",
            value=f"{humidity}%"
        )

    with col3:
        st.metric(
            label="💨 Wind Speed",
            value=f"{wind_speed} km/h"
        )

    with col4:
        st.metric(
            label="☁️ Condition",
            value=condition
        )