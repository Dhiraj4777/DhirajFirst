import streamlit as st
from data import *

st.set_page_config(
    page_title="Train Ticket Booking",
    page_icon="🚆",
    layout="centered"
)

st.title("🚆 Train Ticket Booking")
st.write("Book your train ticket easily")

st.divider()

# Journey Details
st.subheader("📍 Journey Details")

col1, col2 = st.columns(2)

with col1:
    from_station = st.selectbox(
        "From",
        ["Mumbai", "Pune", "Nashik", "Nagpur", "Delhi"]
    )

with col2:
    to_station = st.selectbox(
        "To",
        ["Pune", "Mumbai", "Nashik", "Nagpur", "Delhi"]
    )

journey_date = st.date_input("📅 Journey Date")

st.divider()

# Train Selection
st.subheader("🚆 Select Train")

train = st.selectbox(
    "Choose Train",
    [
        "Deccan Express - 11007",
        "Mumbai Rajdhani - 12951",
        "Duronto Express - 12220",
        "Vande Bharat Express - 22223"
    ]
)

travel_class = st.selectbox(
    "💺 Class",
    [
        "Sleeper (SL)",
        "AC 3 Tier (3A)",
        "AC 2 Tier (2A)",
        "AC First Class (1A)"
    ]
)

st.divider()

# Passenger Details
st.subheader("👤 Passenger Details")

name = st.text_input("Full Name")

age = st.number_input(
    "Age",
    min_value=1,
    max_value=100,
    value=18
)

gender = st.selectbox(
    "Gender",
    ["Male", "Female", "Other"]
)

phone = st.text_input("📱 Mobile Number")

st.divider()

# Booking
if st.button("🎫 Book Ticket", use_container_width=True):

    if from_station == to_station:
        st.error("❌ From and To stations cannot be the same.")

    elif name == "":
        st.warning("⚠️ Please enter passenger name.")

    elif phone == "":
        st.warning("⚠️ Please enter mobile number.")

    else:
        st.success("✅ Ticket booked successfully!")

        st.subheader("🎟️ Booking Details")

        st.write(f"**Passenger:** {name}")
        st.write(f"**Age:** {age}")
        st.write(f"**Gender:** {gender}")
        st.write(f"**Mobile:** {phone}")
        st.write(f"**From:** {from_station}")
        st.write(f"**To:** {to_station}")
        st.write(f"**Journey Date:** {journey_date}")
        st.write(f"**Train:** {train}")
        st.write(f"**Class:** {travel_class}")

        st.info("💳 Payment successful. Your ticket has been confirmed.")