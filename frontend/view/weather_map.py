
import streamlit as st
import folium
from streamlit_folium import st_folium
from backend.weather_api import get_current_weather


def render():

    # PAGE STYLING
    st.markdown("""
    <style>
    .map-hero {
        background: linear-gradient(120deg, #E9DDFF, #DCCBFA);
        padding: 35px;
        border-radius: 24px;
        margin-bottom: 25px;
    }
    .map-hero h1 { color: #563B7D; }
    .map-hero p { color: #765F95; }

    .weather-box {
        background: linear-gradient(120deg, #F0E9FF, #E9DDFF);
        padding: 25px;
        border-radius: 18px;
        border: 1px solid #DCCBFA;
        margin-top: 15px;
        margin-bottom: 20px;
    }
    .weather-box h2 { color: #563B7D; }
    .weather-box h1 {
        color: #7652A5;
        font-size: 48px;
    }
    .weather-box h3 { color: #765F95; }
    </style>

    <div class="map-hero">
        <h1>🗺️ Interactive Weather Map</h1>
        <p>Explore real-time weather across major Indian cities.</p>
    </div>
    """, unsafe_allow_html=True)

    # INDIAN CITY LOCATIONS
    locations = {
        "Chennai": [13.0827, 80.2707],
        "Coimbatore": [11.0168, 76.9558],
        "Bangalore": [12.9716, 77.5946],
        "Mumbai": [19.0760, 72.8777],
        "Delhi": [28.6139, 77.2090],
        "Hyderabad": [17.3850, 78.4867],
        "Kochi": [9.9312, 76.2673],
        "Madurai": [9.9252, 78.1198],
        "Kolkata": [22.5726, 88.3639],
        "Pune": [18.5204, 73.8567],
        "Jaipur": [26.9124, 75.7873],
        "Ahmedabad": [23.0225, 72.5714],
        "Lucknow": [26.8467, 80.9462],
        "Bhopal": [23.2599, 77.4126],
        "Visakhapatnam": [17.6868, 83.2185]
    }

    # INTERACTIVE MAP
    st.subheader("🌍 Interactive Indian Weather Map")

    weather_map = folium.Map(
        location=[20.5937, 78.9629],
        zoom_start=5,
        tiles="OpenStreetMap"
    )

    for city, coordinates in locations.items():

        folium.Marker(
            location=coordinates,
            tooltip=f"Explore {city}",
            popup=f"<b>{city}</b><br>Click to explore weather.",
            icon=folium.Icon(
                color="purple",
                icon="cloud",
                prefix="fa"
            )
        ).add_to(weather_map)

    map_data = st_folium(
        weather_map,
        width=None,
        height=500,
        key="india_weather_map"
    )

    # AUTOMATIC CITY SELECTION
    if map_data and map_data.get("last_object_clicked"):

        clicked_location = map_data["last_object_clicked"]

        clicked_lat = clicked_location.get("lat")
        clicked_lon = clicked_location.get("lng")

        if clicked_lat is not None and clicked_lon is not None:

            for city, coordinates in locations.items():

                if (
                    abs(clicked_lat - coordinates[0]) < 0.01
                    and abs(clicked_lon - coordinates[1]) < 0.01
                ):
                    st.session_state["weather_map_city"] = city
                    break

    st.markdown("---")

    # CITY SELECTION
    st.subheader("📍 Explore Indian Cities")

    selected_city = st.selectbox(
        "Select a City",
        list(locations.keys()),
        key="weather_map_city"
    )

    latitude, longitude = locations[selected_city]

    col1, col2 = st.columns(2)
    col1.metric("Latitude", latitude)
    col2.metric("Longitude", longitude)

    st.markdown("---")

    # LIVE WEATHER
    st.subheader(f"🌤️ Live Weather – {selected_city}")

    if st.button(
        "Get Live Weather",
        width="stretch",
        key="map_weather_button"
    ):

        with st.spinner("Fetching live weather..."):

            weather = get_current_weather(selected_city)

            if "error" in weather:
                st.error(weather["error"])
                st.session_state.pop("map_weather_data", None)
            else:
                st.session_state["map_weather_data"] = weather

    weather = st.session_state.get("map_weather_data")

    if weather and weather.get("city") == selected_city:

        st.markdown(
            f"""
            <div class="weather-box">
                <h2>{weather['city']}, {weather['country']}</h2>
                <h1>{weather['temperature']}°C</h1>
                <h3>{weather['description'].title()}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

        c1, c2, c3 = st.columns(3)

        c1.metric("Feels Like", f"{weather['feels_like']}°C")
        c2.metric("Humidity", f"{weather['humidity']}%")
        c3.metric(
            "Wind Speed",
            f"{weather['wind_speed'] * 3.6:.1f} km/h"
        )

        st.metric("Pressure", f"{weather['pressure']} hPa")

    else:
        st.info(
            "Click 'Get Live Weather' to view selected city's weather."
        )

    # FOOTER
    st.caption(
        "SkySense AI | Interactive Geographic Weather Explorer"
    )
