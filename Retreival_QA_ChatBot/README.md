# Codebasics LangChain QA

A small demo project showing how to index a CSV FAQ dataset into a FAISS vector store and query it
through a Google Generative AI LLM (Gemini) using LangChain-style pipelines.

## Repo Structure

├─ README.md
├─ requirements.txt
├─ .env.template
├─ main.py
├─ langchain_helper.py
├─ langchain_helper_v2.py
├─ faiss_store_hf_dummy_creator.py
├─ data/
│ └─ codebasics_faqs.csv
└─ faiss_store_local/


## Quickstart (local dev)

1. Create virtual environment and install:
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Copy .env.template to .env and edit:
- cp .env.template .env # Edit .env to add GOOGLE_API_KEY and optionally CSV_DATA_PATH

3. Put your CSV in ./data/codebasics_faqs.csv. CSV must contain a column named prompt which has the document text.

4. Build the FAISS vector store (one-time):
- python -c "from langchain_helper import create_vector_db; create_vector_db()"
# or use the v2 class:
- python -c "from langchain_helper_v2 import KnowledgeAssistant; KnowledgeAssistant().create_vector_db()"
This will create a ./faiss_store_local directory with the persisted index.

5. Run the Streamlit UI:
- streamlit run main.py

6. If you don't want to build a real FAISS index, create a dummy placeholder:
- python faiss_store_hf_dummy_creator.py

