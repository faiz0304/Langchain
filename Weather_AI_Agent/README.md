# 🌦 AI Weather Dashboard (LangChain + Groq + Streamlit)

A **real-time AI-powered weather dashboard** built using **LangChain Agents**, **Groq LLM**, **OpenWeatherMap API**, and **Streamlit**.

This project demonstrates **tool-calling AI agents**, clean backend architecture, and an attractive interactive UI.

---

## 🚀 Features

- 🌍 Real-time weather for **any city in the world**
- 🤖 AI Agent with **tool-calling**
- ⚡ Ultra-fast inference using **Groq (LLaMA 3.1)**
- 🎨 Colorful Streamlit dashboard with animations
- 🔐 Secure API key handling using `.env`
- 🧩 Modular & production-ready architecture

---

## 🗂 Project Structure

```
WeatherAgent_Langchain/
│
├── main.py          # AI agent logic (Groq + LangChain)
├── tools.py         # Weather API tool (OpenWeatherMap)
├── server.py        # Streamlit dashboard
├── .env             # API keys (not committed)
├── .gitignore       # Git ignore rules
├── UI_Snapshot.png  # Dashboard preview
└── README.md
```

---

## 🧠 Architecture Overview

```
User (UI)
   ↓
Streamlit (server.py)
   ↓
LangChain Agent (main.py)
   ↓
Weather Tool (tools.py)
   ↓
OpenWeatherMap API
```

---

## 🔑 Required API Keys

You need **two API keys**:

### 1️⃣ Groq API Key
- Sign up: https://console.groq.com
- Used for LLM inference

### 2️⃣ OpenWeatherMap API Key
- Sign up: https://openweathermap.org/api
- Used for real-time weather data

---

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv myenv
myenv\Scripts\activate   # Windows
```

---

### 2️⃣ Install Dependencies

```bash
pip install langchain langchain-groq streamlit python-dotenv requests
```

---

### 3️⃣ Create `.env` File

```env
GROQ_API_KEY=your_groq_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
```

⚠️ Never push `.env` to GitHub.

---

### 4️⃣ Run the Dashboard

```bash
streamlit run server.py
```

Open browser at:
```
http://localhost:8501
```

---

## 🖼 UI Preview

![UI Preview](UI_Snapshot.png)

---

## 🛡 Security Best Practices

- `.env` file ignored via `.gitignore`
- No API keys hardcoded
- Timeouts & error handling in API calls

---

## 🧪 Example Query

```
What is the weather in Karachi?
```

### Output:
```
🌍 Karachi, PK
🌡 Temperature: 29°C
☁ Condition: Haze
💧 Humidity: 26%
🌬 Wind Speed: 2.5 m/s
```

---

## 🚀 Future Enhancements

- 📊 7-day weather forecast
- 🌫 AQI & pollution data
- 📍 GPS-based auto-location
- ☁ Cloud deployment
- 🌓 Dark / light theme toggle

---

## 👨‍💻 Author

**Faiz Ur Rehman Ashrafi**  
AI / ML Enthusiast | LangChain Agent Builder

---

⭐ If you like this project, give it a star on GitHub!
