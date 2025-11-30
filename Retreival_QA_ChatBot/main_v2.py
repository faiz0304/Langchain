import streamlit as st
from langchain_helper import create_vector_db, get_qa_chain

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="Codebasics QA",
    page_icon="🌱",
    layout="centered",
)

# -------------------------------
# Custom CSS for better styling
# -------------------------------
st.markdown(
    """
<style>
    .main-title {
        font-size: 42px;
        text-align: center;
        font-weight: 800;
        color: #4CAF50;
        margin-bottom: 15px;
    }
    .sub-text {
        text-align: center;
        color: gray;
        font-size: 16px;
        margin-top: -10px;
        margin-bottom: 20px;
    }
    .answer-box {
        background: #F8F9FA;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #E0E0E0;
        font-size: 18px;
    }
</style>
""",
    unsafe_allow_html=True,
)

# -------------------------------
# Title
# -------------------------------
st.markdown('<div class="main-title">Codebasics QA 🌱</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-text">Ask any question related to Codebasics FAQs</div>',
    unsafe_allow_html=True,
)

# -------------------------------
# KB Creation Button
# -------------------------------
st.sidebar.title("⚙️ Admin Controls")
if st.sidebar.button("Create Vector Database"):
    with st.spinner("Creating FAISS Vector Database... Please wait."):
        create_vector_db()
    st.sidebar.success("Vector DB Created Successfully!")

# -------------------------------
# Question Input
# -------------------------------
question = st.text_input(
    "💬 Enter your question:",
    placeholder="Example: Do you offer EMI payments?",
)

# -------------------------------
# Answer Section
# -------------------------------
if question:
    chain = get_qa_chain()

    with st.spinner("Thinking..."):
        response = chain.invoke({"input": question})

    st.subheader("📌 Answer:")
    st.markdown(f'<div class="answer-box">{response}</div>', unsafe_allow_html=True)
