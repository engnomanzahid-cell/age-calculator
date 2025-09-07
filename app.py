import streamlit as st
from datetime import date

st.set_page_config(page_title="Age Calculator", page_icon="🎂", layout="centered")

st.title("🎂 Age Calculator")

# Input: Date of Birth
dob = st.date_input("Select your Date of Birth", min_value=date(1900, 1, 1), max_value=date.today())

if st.button("Calculate Age"):
    today = date.today()
    age_years = today.year - dob.year
    age_months = today.month - dob.month
    age_days = today.day - dob.day

    # Adjust if days/months are negative
    if age_days < 0:
        age_months -= 1
        age_days += (date(today.year, today.month, 1) - date(today.year, today.month - 1, 1)).days

    if age_months < 0:
        age_years -= 1
        age_months += 12

    st.success(f"🎉 Your Age: **{age_years} years, {age_months} months, {age_days} days**")

