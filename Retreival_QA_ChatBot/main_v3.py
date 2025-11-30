import streamlit as st
from langchain_helper import create_vector_db, get_qa_chain
import time

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="Codebasics QA 🌱",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------------------
# Custom CSS for advanced UI
# -------------------------------
st.markdown(
    """
<style>
/* General */
body { background-color: #F5F7FA; font-family: 'Arial', sans-serif; }

/* Title */
.main-title { font-size: 42px; font-weight: 800; color: #4CAF50; text-align: center; margin-bottom: 0px; }
.sub-text { text-align: center; color: gray; font-size: 16px; margin-top: 5px; margin-bottom: 20px; }

/* Chat bubbles */
.user-msg { background-color: #DCF8C6; padding: 12px; border-radius: 12px; max-width: 70%; margin-bottom: 10px; }
.bot-msg { background-color: #FFFFFF; padding: 12px; border-radius: 12px; border: 1px solid #E0E0E0; max-width: 70%; margin-bottom: 10px; }
.msg-container { display: flex; flex-direction: column; }

/* User vs bot alignment */
.user-msg-container { display: flex; justify-content: flex-end; }
.bot-msg-container { display: flex; justify-content: flex-start; }

/* Copy button */
.copy-btn { background-color: #4CAF50; color: white; border: none; padding: 5px 10px; border-radius: 5px; cursor: pointer; font-size: 12px; margin-top: 5px; }

</style>
""",
    unsafe_allow_html=True,
)

# -------------------------------
# Title
# -------------------------------
st.markdown('<div class="main-title">Codebasics QA 🌱</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-text">Ask any question and get answers from Codebasics FAQs</div>',
    unsafe_allow_html=True,
)

# -------------------------------
# Sidebar Admin
# -------------------------------
st.sidebar.title("⚙️ Admin Controls")
if st.sidebar.button("Create Vector Database"):
    with st.spinner("Creating FAISS Vector Database... Please wait."):
        create_vector_db()
    st.sidebar.success("Vector DB Created Successfully!")

st.sidebar.markdown("---")
st.sidebar.markdown(
    "**Tips:**\n- Ask anything related to Codebasics.\n- Use full sentences for better answers."
)

# -------------------------------
# Session State for chat memory
# -------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -------------------------------
# Question Input
# -------------------------------
question = st.text_input(
    "💬 Enter your question here:",
    placeholder="Example: Do you offer EMI payments?",
)

# -------------------------------
# Process Question
# -------------------------------
if question:
    chain = get_qa_chain()

    # Append user question
    st.session_state.chat_history.append({"role": "user", "content": question})

    with st.spinner("Thinking..."):
        time.sleep(0.3)  # small delay for effect
        response = chain.invoke({"input": question})

    # Append bot response
    st.session_state.chat_history.append({"role": "bot", "content": response})

# -------------------------------
# Display Chat History
# -------------------------------
for chat in st.session_state.chat_history:
    if chat["role"] == "user":
        st.markdown(
            f'<div class="user-msg-container"><div class="user-msg">{chat["content"]}</div></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="bot-msg-container"><div class="bot-msg">{chat["content"]}</div></div>',
            unsafe_allow_html=True,
        )
