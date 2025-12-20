# server.py
# Streamlit dashboard for the Weather AI Agent
# UI optimized for readability + smooth UX

import streamlit as st
from main import ask_weather
import time

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="🌦 AI Weather Dashboard", page_icon="🌍", layout="centered"
)

# ------------------ Custom CSS ------------------
st.markdown(
    """
<style>
/* Background gradient */
body {
    background: linear-gradient(135deg, #1f4037, #99f2c8);
}

/* Weather card styling */
.weather-card {
    background: rgba(255, 255, 255, 0.85);   /* More solid for contrast */
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.25);
    color: #1f2933;                          /* Dark readable text */
    font-size: 18px;
    font-weight: 500;
    line-height: 1.6;
    animation: fadeIn 0.6s ease-in-out;
}

/* Fade-in animation */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}
</style>
""",
    unsafe_allow_html=True,
)

# ------------------ Header ------------------
st.markdown(
    "<h1 style='text-align:center; color:black;'>🌦 AI Weather Dashboard</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align:center; color:black;'>Real-time weather powered by AI Agent</p>",
    unsafe_allow_html=True,
)

st.divider()

# ------------------ Input Section ------------------
city = st.text_input("🌍 Enter City Name", placeholder="e.g. Karachi, London, Tokyo")

# ------------------ Button Action ------------------
if st.button("🔍 Get Weather"):
    if not city.strip():
        st.warning("⚠ Please enter a city name.")
    else:
        with st.spinner("Fetching real-time weather... 🌤"):
            time.sleep(1.2)  # UX animation delay
            weather = ask_weather(city)

        st.success("✅ Weather fetched successfully!")

        # Convert newlines to HTML line breaks safely
        formatted_weather = weather.replace("\n", "<br>")

        # ------------------ Weather Card ------------------
        st.markdown(
            f"""
            <div class="weather-card">
                {formatted_weather}
            </div>
            """,
            unsafe_allow_html=True,
        )

# ------------------ Footer ------------------
st.markdown("<br><hr>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:white;'>⚡ Built with LangChain • Groq • OpenWeather • Streamlit</p>",
    unsafe_allow_html=True,
)

# ------------------ Run Command ------------------
# Run in terminal:
# streamlit run server.py
