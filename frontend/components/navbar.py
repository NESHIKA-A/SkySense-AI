import streamlit as st


def render_navbar():

    st.markdown("""
        <div style="
            background: linear-gradient(90deg,#E9DFFF,#D8C5FF);
            padding: 15px 25px;
            border-radius: 15px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        ">
            <h3 style="color:#60418C;margin:0;">
                ☁ SkySense AI
            </h3>

            <span style="color:#60418C;">
                Smart Weather Intelligence
            </span>
        </div>
    """, unsafe_allow_html=True)