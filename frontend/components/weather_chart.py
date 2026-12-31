import streamlit as st
import plotly.express as px
import pandas as pd


def render_weather_chart(data):

    df = pd.DataFrame(data)

    if df.empty:
        st.info("No weather data available.")
        return

    fig = px.line(
        df,
        x="date",
        y="temperature",
        title="Temperature Trends",
        markers=True,
        color_discrete_sequence=["#A78BFA"]
    )

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#F8F5FF",
        plot_bgcolor="#F8F5FF"
    )

    st.plotly_chart(fig, use_container_width=True)