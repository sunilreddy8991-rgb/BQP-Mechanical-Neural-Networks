import streamlit as st


def section_title(title):
    st.subheader(title)


def metric_card(title, value):
    st.write("Metric Card Loaded")
    with st.container(border=True):
        st.caption(title)
        st.markdown(
            f"<h2 style='margin-top:0'>{value}</h2>",
            unsafe_allow_html=True
        )


def success_badge(text):
    st.success(text)


def warning_badge(text):
    st.warning(text)


def error_badge(text):
    st.error(text)


def info_badge(text):
    st.info(text)