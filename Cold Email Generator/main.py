import streamlit as st
from langchain_community.document_loaders import WebBaseLoader

from chains import Chain
from portfolio import Portfolio
from utils import clean_text


def create_streamlit_app(llm, portfolio, clean_text):
    """
    Streamlit Web Application
    - Takes a job page URL
    - Extracts job data
    - Finds related portfolio links
    - Generates cold emails using LLM
    """

    # -----------------------------
    # PAGE HEADER
    # -----------------------------
    st.title("📧 Cold Email Generator")
    st.markdown(
        """
        Generate high-quality **AI-powered cold emails** directly from any job posting URL.  
        Just paste a job listing and let AI handle the research + email writing.  
        """
    )

    # -----------------------------
    # USER INPUT BOX
    # -----------------------------
    url_input = st.text_input(
        "🔗 Enter Job URL",
        value="https://careers.nike.com/lead-sales-rep-nbhd-rnwy-west-central-na/job/R-74785",
        placeholder="Paste job page URL here...",
    )

    submit_button = st.button("🚀 Generate Email", use_container_width=True)

    # ----------------------------------------
    # MAIN ACTION: On Submit
    # ----------------------------------------
    if submit_button:
        try:
            with st.spinner("🔍 Scraping website & extracting job details..."):
                loader = WebBaseLoader([url_input])
                raw_data = loader.load().pop().page_content
                cleaned_data = clean_text(raw_data)

            with st.spinner("🧠 Loading portfolio database..."):
                portfolio.load_portfolio()

            with st.spinner("📄 Extracting job roles from the webpage..."):
                jobs = llm.extract_jobs(cleaned_data)

            st.success(f"✅ Found {len(jobs)} job posting(s)!")
            st.markdown("---")

            # ----------------------------------------
            # SHOW JOBS + EMAILS
            # ----------------------------------------
            for idx, job in enumerate(jobs, start=1):

                with st.expander(f"📌 Job {idx}: {job.get('role', 'Unknown Role')}"):
                    st.json(job)

                skills = job.get("skills", [])

                with st.spinner(
                    f"🔗 Fetching recommended portfolio links for job {idx}..."
                ):
                    links = portfolio.query_links(skills)

                with st.spinner(f"✉️ Generating email for job {idx}..."):
                    email = llm.write_mail(job, links)

                # -------------------------------
                # Display Email in a clean box
                # -------------------------------
                st.subheader(f"📨 Cold Email for Job {idx}")
                st.code(email, language="markdown")
                st.markdown("---")

        except Exception as e:
            st.error(f"❌ An Error Occurred: {e}")


if __name__ == "__main__":
    # Initialize Core Components
    chain = Chain()
    portfolio = Portfolio()

    # Streamlit Page Settings
    st.set_page_config(layout="wide", page_title="Cold Email Generator", page_icon="📧")

    create_streamlit_app(chain, portfolio, clean_text)
