# Research News Paper Agent 📰

This project allows you to fetch news articles from URLs, create embeddings using HuggingFace, store them in FAISS, and query them using Groq LLM via LangChain.

## Features
- Fetch news articles from multiple URLs
- Split text into chunks for better embedding
- Store embeddings in FAISS vectorstore
- Query relevant info from articles using Groq LLM
- Display sources for each answer

## Setup
1. Clone the repo
2. Install dependencies:
```bash
pip install -r requirements.txt
```
## Copy .env.template to .env and add your API keys

## Run Streamlit app:
```bash
streamlit run main.py
```

## Usage

- Input 1-3 news article URLs in the sidebar
- Click Process URLs to load, split, embed, and save the data
- Enter your query in the main UI
- View concise answer along with sourc