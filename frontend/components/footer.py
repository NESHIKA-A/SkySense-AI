import streamlit as st


def render_footer():

    st.markdown("""
        <hr style="border:1px solid #E5D8FF;">

        <div style="
            text-align:center;
            padding:20px;
            color:#8065A6;
            font-size:14px;
        ">
            <p>☁️ SkySense AI</p>
            <p>Beyond The Sky. Beyond The Forecast.</p>
            <p>© 2026 SkySense AI. All Rights Reserved.</p>
        </div>
    """, unsafe_allow_html=True)