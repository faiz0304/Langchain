# tool.py
# This file contains the external tool used by the AI agent
# It fetches real-time weather data using OpenWeatherMap API

import requests
import os
from dotenv import load_dotenv

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_current_weather(city: str) -> str:
    """
    Fetch real-time current weather for a given city.
    Returns clean, human-readable weather information.
    """

    if not OPENWEATHER_API_KEY:
        return "❌ Weather API key is missing."

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": OPENWEATHER_API_KEY, "units": "metric"}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        return (
            f"🌍 **{data['name']}, {data['sys']['country']}**\n\n"
            f"🌡 **Temperature:** {data['main']['temp']}°C\n"
            f"🤒 **Feels Like:** {data['main']['feels_like']}°C\n"
            f"☁ **Condition:** {data['weather'][0]['description'].title()}\n"
            f"💧 **Humidity:** {data['main']['humidity']}%\n"
            f"🌬 **Wind Speed:** {data['wind']['speed']} m/s"
        )

    except requests.exceptions.HTTPError:
        return "❌ City not found. Please check the city name."
    except requests.exceptions.RequestException:
        return "❌ Unable to fetch weather data right now."
