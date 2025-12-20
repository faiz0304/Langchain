# main.py
# This file defines the AI agent and exposes a function
# that can be reused by Streamlit or any backend service

import warnings

warnings.filterwarnings("ignore")

from langchain.agents import create_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

from tools import get_current_weather

load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.1,
)

# Create tool-calling agent
agent = create_agent(
    model=llm,
    tools=[get_current_weather],
    system_prompt=(
        "You are a weather assistant. "
        "Always use the weather tool for weather-related questions. "
        "Return only factual weather information."
    ),
)


def ask_weather(city: str) -> str:
    """
    Public function used by Streamlit UI.
    Returns ONLY the tool output.
    """
    response = agent.invoke(
        {"messages": [{"role": "user", "content": f"What is the weather in {city}?"}]}
    )

    for msg in response["messages"]:
        if msg.__class__.__name__ == "ToolMessage":
            return msg.content

    return "❌ Unable to fetch weather information."


if __name__ == "__main__":
    print("🌦 Weather AI Agent – CLI Test Mode")
    print("Type a city name or press Ctrl+C to exit.\n")

    try:
        while True:
            city = input("🌍 Enter city name: ").strip()
            if not city:
                print("⚠ Please enter a valid city name.\n")
                continue

            result = ask_weather(city)
            print("\n📡 Weather Result:")
            print(result)
            print("-" * 50)

    except KeyboardInterrupt:
        print("\n👋 Exiting Weather AI Agent. Goodbye!")
