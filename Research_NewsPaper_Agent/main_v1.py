# Python 3.10.11
# =====================================
# Research News Paper Agent v1
# Uses: LangChain, HuggingFace Embeddings, Groq LLM, FAISS vector store
# =====================================

import os
import streamlit as st
import pickle
import time
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import UnstructuredURLLoader
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env file (GROQ_API_KEY, etc.)
load_dotenv()

# Streamlit UI setup
st.title("Faiz: News Research Tool 📈")
st.sidebar.title("News Article URLs")

# Input URLs from user (max 3)
urls = [st.sidebar.text_input(f"URL {i+1}") for i in range(3)]
process_url_clicked = st.sidebar.button("Process URLs")

# Path to save FAISS vectorstore pickle file
file_path = r"D:\Langchain_Codebasics\02\05\faiss_store_hf.pkl"

# Placeholder for dynamic updates
main_placeholder = st.empty()

# Initialize the LLM (Groq)
llm = ChatGroq(groq_api_key=os.getenv("GROQ_API_KEY"), model="llama-3.1-8b-instant")

# ------------------- DATA PROCESSING -------------------
if process_url_clicked:
    # Load articles from URLs
    loader = UnstructuredURLLoader(urls=urls)
    main_placeholder.text("Data Loading...Started...✅")
    data = loader.load()

    # Split large text into chunks for embeddings
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ".", ","], chunk_size=1000
    )
    main_placeholder.text("Text Splitter...Started...✅")
    docs = text_splitter.split_documents(data)

    # Create embeddings using HuggingFace and store in FAISS
    embeddings = HuggingFaceEmbeddings()
    vectorstore_hf = FAISS.from_documents(docs, embeddings)
    main_placeholder.text("Embedding Vector Building...✅")
    time.sleep(1)

    # Save FAISS vectorstore to disk
    with open(file_path, "wb") as f:
        pickle.dump(vectorstore_hf, f)

# ------------------- QUERY & ANSWER -------------------
# Prompt template for LLM
prompt = ChatPromptTemplate.from_template(
    """
You are a helpful assistant.
Use ONLY the following documents to answer the question.

Documents:
{context}

Question:
{question}

Answer concisely:
"""
)

# Input user query
query = main_placeholder.text_input("Question: ")

if query and os.path.exists(file_path):
    # Load FAISS vectorstore
    with open(file_path, "rb") as f:
        vectorstore = pickle.load(f)

    retriever = vectorstore.as_retriever()

    # Combine retrieved docs and LLM
    combine_docs_chain = (
        {
            "context": (lambda x: x["input"]) | retriever,
            "question": lambda x: x["input"],
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    chain = combine_docs_chain

    # Invoke LLM → STRING output
    result_text = chain.invoke({"input": query})

    # Fetch retrieved docs for sources
    retrieved_docs = retriever._get_relevant_documents(query, run_manager=None)
    sources = [doc.metadata.get("source", "Unknown Source") for doc in retrieved_docs]
    sources_text = "\n".join(sources)

    # Display results
    result = {"answer": result_text, "sources": sources_text}
    st.header("Answer")
    st.write(result.get("answer"))
    if result.get("sources"):
        st.subheader("Sources:")
        for src in result.get("sources").split("\n"):
            st.write("- " + src)
