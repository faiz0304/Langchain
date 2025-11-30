# Python 3.10.11
# =====================================
# Research News Paper Agent v2
# Simpler retrieval & prompt formatting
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

# Load environment variables (.env)
load_dotenv()

st.title("Faiz: News Research Tool 📈")
st.sidebar.title("News Article URLs")

# Input URLs
urls = [st.sidebar.text_input(f"URL {i+1}") for i in range(3)]
process_url_clicked = st.sidebar.button("Process URLs")
file_path = r"D:\Langchain_Codebasics\02\05\faiss_store_hf.pkl"
main_placeholder = st.empty()
llm = ChatGroq(groq_api_key=os.getenv("GROQ_API_KEY"), model="llama-3.1-8b-instant")

# ------------------- DATA PROCESSING -------------------
if process_url_clicked:
    loader = UnstructuredURLLoader(urls=urls)
    main_placeholder.text("Data Loading...Started...✅")
    data = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ".", ","], chunk_size=1000
    )
    main_placeholder.text("Text Splitter...Started...✅")
    docs = text_splitter.split_documents(data)

    embeddings = HuggingFaceEmbeddings()
    vectorstore_hf = FAISS.from_documents(docs, embeddings)
    main_placeholder.text("Embedding Vector Building...✅")
    time.sleep(1)

    with open(file_path, "wb") as f:
        pickle.dump(vectorstore_hf, f)

# ------------------- QUERY & ANSWER -------------------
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

query = main_placeholder.text_input("Question: ")

if query and os.path.exists(file_path):
    with open(file_path, "rb") as f:
        vectorstore = pickle.load(f)

    retriever = vectorstore.as_retriever()

    # Version 2 logic: manual doc retrieval & prompt formatting
    retrieved_docs = retriever._get_relevant_documents(query, run_manager=None)
    context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])
    llm_input = prompt.format(context=context_text, question=query)

    # Call LLM
    response = llm.invoke(llm_input)
    final_answer = response.content

    # Extract sources
    sources = [doc.metadata.get("source", "Unknown Source") for doc in retrieved_docs]

    # Display output
    st.header("Answer")
    st.write(final_answer)
    st.subheader("Sources:")
    for s in sources:
        st.write("- " + s)
