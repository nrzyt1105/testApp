import streamlit as st
import random

st.set_page_config(page_title="❤️ Date Request ❤️")

st.markdown(
    """
    <style>
    .big{
        text-align:center;
        font-size:42px;
        font-weight:bold;
        margin-bottom:30px;
    }

    div.stButton > button{
        height:60px;
        width:160px;
        font-size:22px;
        border-radius:12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    '<div class="big">Do you want to date with me? ❤️</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    if st.button("YES ❤️"):
        st.balloons()
        st.success("YAY ❤️")

with col2:

    messages = [
        "No",
        "Are you sure?",
        "Try again",
        "Wrong button 😅",
        "Still no?",
        "Nice try 😂",
        "Not working 👀"
    ]

    if st.button(random.choice(messages)):
        st.rerun()