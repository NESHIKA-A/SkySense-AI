
import streamlit as st
from backend.weather_api import get_current_weather


def render():

    # ==============================
    # PAGE DESIGN
    # ==============================

    st.markdown("""
    <style>
    .alert-hero {
        background: linear-gradient(120deg,#E9DDFF,#DCCBFA);
        padding: 35px;
        border-radius: 24px;
        margin-bottom: 25px;
    }

    .alert-hero h1 {
        color: #563B7D;
        font-size: 36px;
    }

    .alert-hero p {
        color: #765F95;
    }

    .alert-card {
        background: white;
        padding: 22px;
        border-radius: 18px;
        border: 1px solid #E9DFFA;
        margin-bottom: 15px;
    }
    </style>
    """, unsafe_allow_html=True)

    # ==============================
    # HERO
    # ==============================

    st.markdown("""
    <div class="alert-hero">
        <h1>🚨 Smart Weather Alerts</h1>
        <p>Stay informed. Stay prepared. Stay safe.</p>
    </div>
    """, unsafe_allow_html=True)

    # ==============================
    # LIVE WEATHER ALERTS
    # ==============================

    st.markdown("### 🌍 Live Weather Alert Checker")

    city = st.text_input(
        "Enter City Name",
        value=st.session_state.get("default_city", "Coimbatore"),
        key="alert_live_city"
    )

    if st.button("🔍 Check Live Weather Alerts", width="stretch"):

        if not city.strip():
            st.warning("Please enter a city name.")

        else:
            with st.spinner("Checking current weather conditions..."):

                weather = get_current_weather(city.strip())

                if "error" in weather:
                    st.error(weather["error"])

                else:

                    temperature = weather["temperature"]
                    humidity = weather["humidity"]
                    wind = weather["wind_speed"] * 3.6
                    condition = weather["description"].lower()

                    live_alerts = []

                    if temperature >= 40:
                        live_alerts.append((
                            "CRITICAL",
                            "Extreme Heat",
                            "Very high temperature. Avoid direct sunlight and stay hydrated."
                        ))

                    elif temperature >= 35:
                        live_alerts.append((
                            "HIGH",
                            "Heat Warning",
                            "High temperature detected. Drink plenty of water."
                        ))

                    if "thunderstorm" in condition:
                        live_alerts.append((
                            "HIGH",
                            "Thunderstorm",
                            "Thunderstorm conditions detected. Stay indoors if possible."
                        ))

                    elif "rain" in condition or "drizzle" in condition:
                        live_alerts.append((
                            "MODERATE",
                            "Rain Alert",
                            "Rain is currently reported. Carry an umbrella."
                        ))

                    if wind >= 54:
                        live_alerts.append((
                            "HIGH",
                            "Strong Wind",
                            "Strong winds detected. Avoid unsafe outdoor areas."
                        ))

                    if "fog" in condition or "mist" in condition:
                        live_alerts.append((
                            "MODERATE",
                            "Fog Alert",
                            "Reduced visibility may occur. Travel carefully."
                        ))

                    if humidity >= 90:
                        live_alerts.append((
                            "MODERATE",
                            "High Humidity",
                            "Very high humidity detected. Stay cool and hydrated."
                        ))

                    st.session_state["live_weather_alerts"] = live_alerts
                    st.session_state["live_alert_city"] = weather["city"]
                    st.session_state["live_alert_weather"] = weather

    # ==============================
    # DISPLAY LIVE ALERTS
    # ==============================

    if "live_alert_weather" in st.session_state:

        weather = st.session_state["live_alert_weather"]
        live_alerts = st.session_state["live_weather_alerts"]

        st.markdown("---")
        st.markdown(f"### 📍 {weather['city']}, {weather['country']}")

        col1, col2, col3 = st.columns(3)

        col1.metric("Temperature", f"{weather['temperature']} °C")
        col2.metric("Humidity", f"{weather['humidity']}%")
        col3.metric(
            "Wind Speed",
            f"{weather['wind_speed'] * 3.6:.1f} km/h"
        )

        st.markdown("### 🚨 Weather Warning Results")

        if live_alerts:

            for severity, title, message in live_alerts:

                if severity == "CRITICAL":
                    st.error(f"🔴 {severity} | {title}\n\n{message}")

                elif severity == "HIGH":
                    st.warning(f"🟠 {severity} | {title}\n\n{message}")

                else:
                    st.info(f"🔵 {severity} | {title}\n\n{message}")

        else:
            st.success(
                "✅ No warning conditions detected in the current weather data."
            )

        st.caption(
            "Warnings are based on current weather measurements, "
            "not official emergency alerts."
        )

    # ==============================
    # CREATE CUSTOM ALERT
    # ==============================

    st.markdown("---")
    st.markdown("### 🔔 Create Custom Weather Alert")

    alert_city = st.text_input(
        "📍 Enter City",
        key="custom_alert_city"
    )

    alert_type = st.selectbox(
        "Select Alert Type",
        [
            "Heavy Rain",
            "Thunderstorm",
            "Extreme Heat",
            "Strong Wind",
            "Flood Warning",
            "Fog Alert"
        ]
    )

    severity = st.select_slider(
        "Alert Severity",
        options=["Low", "Moderate", "High", "Critical"]
    )

    if st.button("➕ Create Alert", width="stretch"):

        if alert_city.strip():

            st.session_state.setdefault("weather_alerts", [])

            st.session_state.weather_alerts.append({
                "city": alert_city.strip(),
                "type": alert_type,
                "severity": severity
            })

            st.success(f"Custom alert created for {alert_city}!")
            st.rerun()

        else:
            st.warning("Please enter a city name.")

    # ==============================
    # ACTIVE CUSTOM ALERTS
    # ==============================

    st.markdown("---")
    st.markdown("### 📋 Active Custom Alerts")

    alerts = st.session_state.get("weather_alerts", [])

    if alerts:

        for i, alert in enumerate(alerts):

            st.markdown(f"""
            <div class="alert-card">
                <h3>📍 {alert['city']}</h3>
                <p>Weather: {alert['type']}</p>
                <p>Severity: {alert['severity']}</p>
            </div>
            """, unsafe_allow_html=True)

            if st.button("🗑️ Delete Alert", key=f"delete_alert_{i}"):

                alerts.pop(i)
                st.rerun()

    else:
        st.info("No custom alerts created yet.")

    st.markdown("---")
    st.caption("SkySense AI | Smart Weather Alert System")
