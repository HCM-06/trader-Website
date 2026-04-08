import streamlit as st
import pandas as pd

st.title("📝 Trader Registration")

st.markdown("Fill your details below:")

name = st.text_input("Name")
number = st.text_input("Mobile Number")
age = st.number_input("Age", min_value=10, max_value=100)
state = st.text_input("State")
city = st.text_input("City")
country = st.text_input("Country")
experience = st.selectbox(
    "Trading Experience",
    ["Beginner", "Intermediate", "Advanced"]
)

if st.button("Submit"):
    data = {
        "Name": name,
        "Number": number,
        "Age": age,
        "State": state,
        "City": city,
        "Country": country,
        "Experience": experience
    }

    df = pd.DataFrame([data])

    df.to_csv("trader_data.csv", mode='a', header=False, index=False)

    st.success("✅ Data submitted successfully!")
    