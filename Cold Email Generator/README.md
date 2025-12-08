# 📧 Cold Email Generator

**AI-powered Cold Email Generator** that extracts job postings from a URL, matches your portfolio, and generates professional cold emails automatically using Groq LLM and LangChain.

---

## 🗂 Project Structure

Cold Email Generator/
├── main.py                  # Streamlit frontend app
├── chains.py                # Handles LLM chains for job extraction & email writing
├── portfolio.py             # Manages portfolio CSV and ChromaDB vector storage
├── utils.py                 # Utility functions (text cleaning)
├── requirements.txt         # Python dependencies
├── project.yml              # Project metadata & environment configuration
├── .env                     # Environment variables (API keys)
├── TechStack_Links.csv      # Optional CSV with links for portfolio mapping
├── Streamlit UI.png         # Screenshot of Streamlit UI
├── resource/
│   └── my_portfolio.csv     # CSV file containing personal portfolio tech stack
├── vectorstore/
│   └── 5e04d476-72f5-4d29-a3f1-f1743f2dd804/
│       ├── chroma.sqlite3
│       ├── data_level0.bin
│       ├── header.bin
│       ├── length.bin
│       └── link_lists.bin
└── __pycache__/             # Python cache (auto-generated)

---

## ⚡ Features

- Scrapes job postings from any career page URL.
- Cleans and normalizes text (HTML tags, URLs, special characters removed).
- Extracts structured job data: role, experience, skills, and description.
- Matches skills to your personal portfolio using ChromaDB vector embeddings.
- Generates professional cold emails highlighting your portfolio & company capabilities.
- Streamlit UI with job expanders, code blocks, and loading spinners for better UX.

---

## 🛠 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/cold-email-generator.git
cd cold-email-generator
```

2. Create a virtual environment (recommended):

```bash
python -m venv venv
# Activate venv (Windows)
venv\Scripts\activate
# Activate venv (Linux/Mac)
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the root directory (see guide below).

---

## 📝 .env Configuration

```env
# Your Groq API key
GROQ_API_KEY=YOUR_API_KEY_HERE

# Optional: specify portfolio CSV path
# PORTFOLIO_PATH=resource/my_portfolio.csv
```

> ⚠️ Keep `.env` secret and do not push to public repositories.

---

## 🚀 Usage

1. Run Streamlit app:

```bash
streamlit run main.py
```

2. Open the URL in browser (default: `http://localhost:8501`).
3. Enter the career page URL of the job posting.
4. Click **Generate Email**.
5. View:
   - Extracted job details (expanders)
   - Generated cold emails (Markdown code blocks)
   - Recommended portfolio links included automatically

---

## 🔧 How It Works

1. **Text Scraping & Cleaning**  
   `WebBaseLoader` loads web page content, `clean_text` removes HTML tags, URLs, and special characters.

2. **Job Extraction**  
   `Chain.extract_jobs()` uses Groq LLM to parse structured JSON of job postings.

3. **Portfolio Matching**  
   `Portfolio.load_portfolio()` stores your tech stack in ChromaDB; `query_links()` fetches relevant links for each job.

4. **Email Generation**  
   `Chain.write_mail()` creates a professional cold email for each job using the job description and portfolio links.

5. **UI Rendering**  
   Streamlit displays job details in expanders and generated emails in Markdown blocks with loading spinners for smooth UX.

---

## 📂 CSV Format (my_portfolio.csv)

| Techstack       | Links                               |
|-----------------|-------------------------------------|
| Python, Pandas  | https://github.com/faiz0304/pandas  |
| Machine Learning| https://github.com/faiz0304/ml      |
| Arduino         | https://github.com/faiz0304/arduino |

> Ensure columns **Techstack** and **Links** exist exactly as above.

---

## 📝 Requirements

Python 3.9+ and the following packages (from `requirements.txt`):

```
streamlit
langchain
langchain-community
langchain-core
langchain-groq
chromadb
pandas
python-dotenv
requests
beautifulsoup4
tqdm
```

---

## 🌐 Environment Variables

- `GROQ_API_KEY`: Required to access Groq LLM.  
- Optionally, `PORTFOLIO_PATH` can be set to specify a custom CSV path.

---

## 🖼 Screenshots

![Streamlit UI](Streamlit%20UI.png)

---

## 👤 Author

**Faiz Ur Rehman Ashrafi**  
Email: faiz@example.com  
GitHub: [faiz0304](https://github.com/faiz0304)

---

## ⚖️ License

MIT License – see `LICENSE` file for details.

---

## 💡 Future Enhancements

- Copy-to-clipboard button for generated emails  
- Download emails as PDF  
- Dark/Light mode toggle in UI  
- Save email history  
- Integration with other LLMs (OpenAI, GPT-4, etc.)  
- Multi-language email genera