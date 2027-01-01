
import streamlit as st
import pandas as pd
import plotly.express as px
from backend.weather_api import get_current_weather
from backend.database import get_weather_history


def render():

    st.markdown("""
    <style>
    .analytics-hero {
        background: linear-gradient(120deg,#E9DDFF,#DCCBFA);
        padding: 35px;
        border-radius: 24px;
        margin-bottom: 25px;
    }

    .analytics-hero h1 {
        color: #563B7D;
    }

    .analytics-hero p {
        color: #765F95;
    }
    </style>

    <div class="analytics-hero">
        <h1>📊 Weather Analytics</h1>
        <p>Explore real-time weather patterns through intelligent data visualization.</p>
    </div>
    """, unsafe_allow_html=True)

    # CITY LIST

    cities = [
        "Chennai", "Coimbatore", "Bangalore",
        "Mumbai", "Delhi", "Hyderabad",
        "Kochi", "Madurai", "Kolkata",
        "Pune", "Jaipur", "Ahmedabad",
        "Lucknow", "Bhopal", "Visakhapatnam"
    ]

    st.subheader("🌍 Select Cities for Analytics")

    selected_cities = st.multiselect(
        "Choose cities",
        cities,
        default=["Chennai", "Coimbatore", "Bangalore"],
        key="analytics_cities"
    )

    # FETCH LIVE DATA

    if st.button(
        "🔄 Generate Live Analytics",
        width="stretch",
        key="analytics_fetch"
    ):

        if not selected_cities:
            st.warning("Please select at least one city.")

        else:

            weather_records = []
            progress = st.progress(0)

            with st.spinner("Collecting live weather data..."):

                for index, city in enumerate(selected_cities):

                    weather = get_current_weather(city)

                    if "error" not in weather:

                        weather_records.append({
                            "City": weather["city"],
                            "Country": weather["country"],
                            "Temperature (°C)": weather["temperature"],
                            "Feels Like (°C)": weather["feels_like"],
                            "Humidity (%)": weather["humidity"],
                            "Wind Speed (km/h)": round(
                                weather["wind_speed"] * 3.6, 2
                            ),
                            "Pressure (hPa)": weather["pressure"],
                            "Weather Condition": weather["description"].title()
                        })

                    else:
                        st.warning(f"{city}: {weather['error']}")

                    progress.progress((index + 1) / len(selected_cities))

            if weather_records:
                st.session_state["analytics_data"] = pd.DataFrame(
                    weather_records
                )
            else:
                st.session_state.pop("analytics_data", None)
                st.error("Unable to retrieve weather data.")

    # DISPLAY ANALYTICS

    data = st.session_state.get("analytics_data")

    if data is not None and not data.empty:

        st.markdown("---")
        st.subheader("📌 Weather Performance Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Temperature",
            f"{data['Temperature (°C)'].mean():.1f}°C"
        )

        col2.metric(
            "Average Humidity",
            f"{data['Humidity (%)'].mean():.1f}%"
        )

        col3.metric(
            "Average Wind Speed",
            f"{data['Wind Speed (km/h)'].mean():.1f} km/h"
        )

        # COMMON DARK THEME

        def apply_dark_theme(fig):

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#211A35",
                plot_bgcolor="#211A35",
                font=dict(
                    family="Arial",
                    color="#F3EFFF",
                    size=14
                ),
                title=dict(
                    font=dict(
                        color="#E9DDFF",
                        size=20
                    ),
                    x=0.03
                ),
                xaxis=dict(
                    title_font=dict(color="#E9DDFF", size=14),
                    tickfont=dict(color="#F3EFFF", size=12),
                    showgrid=False,
                    showline=True,
                    linecolor="#8068A5",
                    zeroline=False
                ),
                yaxis=dict(
                    title_font=dict(color="#E9DDFF", size=14),
                    tickfont=dict(color="#F3EFFF", size=12),
                    gridcolor="#514267",
                    showline=False,
                    zeroline=False
                ),
                margin=dict(l=65, r=45, t=75, b=65),
                height=480
            )

            return fig

        # TEMPERATURE ANALYSIS

        st.markdown("---")
        st.subheader("🌡️ Temperature Analysis")

        fig1 = px.bar(
            data,
            x="City",
            y="Temperature (°C)",
            color="City",
            text="Temperature (°C)",
            title="Live City Temperature Comparison",
            color_discrete_sequence=[
                "#542080",
                "#7040A0",
                "#8958BA",
                "#A477D0",
                "#633A91",
                "#7C4DB0",
                "#4B286E",
                "#9568C5"
            ]
        )

        fig1.update_traces(
            texttemplate="%{text:.1f}°C",
            textposition="outside",
            textfont=dict(color="#FFFFFF", size=14),
            cliponaxis=False,
            marker_line_color="#DCCBFA",
            marker_line_width=1
        )

        fig1 = apply_dark_theme(fig1)
        fig1.update_layout(showlegend=False)

        st.plotly_chart(fig1, width="stretch")

        # HUMIDITY ANALYSIS

        st.markdown("---")
        st.subheader("💧 Humidity Analysis")

        fig2 = px.bar(
            data,
            x="City",
            y="Humidity (%)",
            color="Humidity (%)",
            text="Humidity (%)",
            title="Live City Humidity Levels",
            color_continuous_scale=[
                "#3B176B",
                "#7040A0",
                "#A477D0",
                "#DCCBFA"
            ]
        )

        fig2.update_traces(
            texttemplate="%{text:.0f}%",
            textposition="outside",
            textfont=dict(color="#FFFFFF", size=14),
            cliponaxis=False,
            marker_line_color="#DCCBFA",
            marker_line_width=1
        )

        fig2 = apply_dark_theme(fig2)

        fig2.update_layout(
            coloraxis_colorbar=dict(
                title=dict(
                    text="Humidity (%)",
                    font=dict(color="#E9DDFF")
                ),
                tickfont=dict(color="#F3EFFF")
            )
        )

        st.plotly_chart(fig2, width="stretch")

        # WIND SPEED ANALYSIS

        st.markdown("---")
        st.subheader("💨 Wind Speed Analysis")

        fig3 = px.bar(
            data,
            x="City",
            y="Wind Speed (km/h)",
            color="City",
            text="Wind Speed (km/h)",
            title="Live Wind Speed Comparison",
            color_discrete_sequence=[
                "#542080",
                "#7040A0",
                "#8958BA",
                "#A477D0",
                "#633A91",
                "#7C4DB0",
                "#4B286E",
                "#9568C5"
            ]
        )

        fig3.update_traces(
            texttemplate="%{text:.1f} km/h",
            textposition="outside",
            textfont=dict(color="#FFFFFF", size=13),
            cliponaxis=False,
            marker_line_color="#DCCBFA",
            marker_line_width=1
        )

        fig3 = apply_dark_theme(fig3)
        fig3.update_layout(showlegend=False)

        st.plotly_chart(fig3, width="stretch")

        # WEATHER DATA TABLE

        st.markdown("---")
        st.subheader("📋 Live Weather Data")

        st.dataframe(
            data,
            width="stretch",
            hide_index=True
        )

        # CSV DOWNLOAD

        csv_data = data.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Analytics CSV",
            data=csv_data,
            file_name="SkySense_Weather_Analytics.csv",
            mime="text/csv",
            width="stretch"
        )

    else:

        st.info(
            "Select cities and click Generate Live Analytics "
            "to view real-time weather statistics."
        )
        # DATABASE WEATHER HISTORY

    st.markdown("---")
    st.subheader("🗄️ Saved Weather History")

    history = get_weather_history()

    if history:

        history_df = pd.DataFrame(
            history,
            columns=[
                "ID",
                "City",
                "Temperature (°C)",
                "Humidity (%)",
                "Wind Speed (m/s)",
                "Recorded At"
            ]
        )

        st.dataframe(
            history_df,
            width="stretch",
            hide_index=True
        )

        st.success(
            f"Total {len(history_df)} weather records saved in database."
        )

    else:
        st.info("No weather history available yet.")

    st.caption(
        "SkySense AI | Real-Time Weather Intelligence Analytics"
    )
