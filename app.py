
import streamlit as st
import pandas as pd

st.set_page_config(page_title="My Dashboard", layout="wide")

st.title("My Python Learning Dashboard")
st.write("Welcome! This is my first Streamlit application.")

st.subheader("Explore data")

data = pd.DataFrame({
    "Month": ["January", "February", "March", "April"],
    "Activities": [10, 15, 12, 20]
})

st.bar_chart(data.set_index("Month"))

st.subheader("Interactive example")

number = st.slider("Choose a number", 1, 100, 25)

st.success(f"You selected {number}")

st.caption("Built with Python and Streamlit")
