import streamlit as st


def render_header(title, subtitle):

    st.markdown(f"""
        <div style="
            padding: 25px;
            border-radius: 18px;
            background: linear-gradient(135deg,#EDE4FF,#DCCBFF);
            margin-bottom: 20px;
        ">
            <h1 style="
                color: #65458F;
                font-size: 32px;
                margin-bottom: 8px;
            ">
                {title}
            </h1>

            <p style="
                color: #8065A6;
                font-size: 16px;
                margin: 0;
            ">
                {subtitle}
            </p>
        </div>
    """, unsafe_allow_html=True)