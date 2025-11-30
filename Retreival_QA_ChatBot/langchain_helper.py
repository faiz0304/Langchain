# langchain_helper.py
"""
Usage:
- Set GOOGLE_API_KEY in .env (or system env).
- Provide CSV path via CSV_DATA_PATH env var or default ./data/codebasics_faqs.csv
- Provide VECTORDB_PATH via VECTORDB_PATH env var (default ./faiss_index)
- Run `create_vector_db()` once to generate the local FAISS store.
- Use `get_qa_chain()` to get the chain and call .invoke({"input": "..."}) on it.
"""

import os
import warnings
from typing import Any

warnings.filterwarnings("ignore")

# Load environment variables from .env if present
from dotenv import load_dotenv

load_dotenv()

# Try to import the LangChain components from multiple possible packages (robust)
try:
    # Prefer newer langchain package structure if installed
    from langchain.document_loaders import CSVLoader  # type: ignore
    from langchain.vectorstores import FAISS  # type: ignore
    from langchain.prompts import ChatPromptTemplate  # type: ignore
    from langchain.output_parsers import StrOutputParser  # type: ignore

    # Embeddings/LLM from google genai integration (may vary by environment)
    from langchain_google_genai import (
        ChatGoogleGenerativeAI,
        GoogleGenerativeAIEmbeddings,
    )
except Exception:
    # Fallback to community package names you used originally
    try:
        from langchain_community.document_loaders import CSVLoader  # type: ignore
        from langchain_community.vectorstores import FAISS  # type: ignore
        from langchain_core.prompts import ChatPromptTemplate  # type: ignore
        from langchain_core.output_parsers import StrOutputParser  # type: ignore
        from langchain_google_genai import (
            ChatGoogleGenerativeAI,
            GoogleGenerativeAIEmbeddings,
        )
    except Exception as e:
        raise ImportError(
            "Failed to import LangChain components. Make sure you installed required packages. "
            "Original error: " + str(e)
        )

# Optional math/np for fallback embeddings
import numpy as np

# Environment-configurable defaults
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
CSV_DATA_PATH = os.getenv("CSV_DATA_PATH", "./data/codebasics_faqs.csv")
# For FAISS local storage we'll use a directory path (LangChain usually writes multiple files)
VECTORDB_PATH = os.getenv("VECTORDB_PATH", "./faiss_store_local")

# LLM client initialization (Gemini)
# Use sensible defaults and allow overrides via environment variables
_llm_model = os.getenv("GOOGLE_LLM_MODEL", "gemini-2.5-flash")
_llm_temperature = float(os.getenv("GOOGLE_LLM_TEMPERATURE", "0.6"))

llm = ChatGoogleGenerativeAI(
    api_key=GOOGLE_API_KEY,
    model=_llm_model,
    temperature=_llm_temperature,
    # Keep these None to let the client/binding choose, but we pass guardrails
    max_tokens=None,
    timeout=None,
    max_retries=2,
)

# Embeddings client: try to use official Google embedding; otherwise create a safe fallback.
try:
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
except Exception:
    # Fallback embedding class (random vectors) for offline/dummy testing
    class DummyEmbeddings:
        def __init__(self, dim: int = 1536):
            self.dim = dim

        def embed_documents(self, texts):
            # Return deterministic random vectors based on each text
            out = []
            for t in texts:
                seed = sum(ord(c) for c in str(t)) % (2**32)
                rng = np.random.RandomState(seed)
                out.append(rng.rand(self.dim).astype(float).tolist())
            return out

        def embed_query(self, text):
            seed = sum(ord(c) for c in str(text)) % (2**32)
            rng = np.random.RandomState(seed)
            return rng.rand(self.dim).astype(float).tolist()

    embeddings = DummyEmbeddings(dim=int(os.getenv("DUMMY_EMB_DIM", "1536")))

# Helper: ensure vectordb path is a directory (LangChain FAISS usually persists multiple files)
if not os.path.exists(VECTORDB_PATH):
    os.makedirs(VECTORDB_PATH, exist_ok=True)


def create_vector_db(
    csv_path: str | None = None, persist_path: str | None = None
) -> None:
    """
    Create a FAISS vector store from a CSV file.
    csv_path: path to the CSV file. Default comes from CSV_DATA_PATH env or ./data/codebasics_faqs.csv
    persist_path: directory where the vector DB will be saved. Default from VECTORDB_PATH env.

    This saves the vector store locally (persist directory). Running this is a one-time
    expensive operation; call only when your data changes or for first-time setup.
    """
    csv_path = csv_path or CSV_DATA_PATH
    persist_path = persist_path or VECTORDB_PATH

    if not os.path.exists(csv_path):
        raise FileNotFoundError(
            f"CSV file not found at {csv_path}. Please set CSV_DATA_PATH or place your csv there."
        )

    # CSVLoader expects either a path or arguments depending on the version. We pass the file path.
    loader = CSVLoader(csv_path, source_column="prompt")
    docs = loader.load()

    # Create vector DB using the selected embeddings
    vectordb = FAISS.from_documents(documents=docs, embedding=embeddings)  # type: ignore

    # Save locally. Different LangChain versions implement save_local or persist.
    try:
        vectordb.save_local(persist_path)
    except Exception:
        # try persist method
        try:
            vectordb.persist(persist_path)
        except Exception as exc:
            raise RuntimeError("Failed to persist FAISS vector store: " + str(exc))

    print(f"Vector DB created and saved to: {persist_path}")


def _load_vector_db(persist_path: str | None = None) -> Any:
    """
    Try to load FAISS vector DB from local path. If not available, returns None.
    We allow dangerous deserialization flag for compatibility, but handle exceptions gracefully.
    """
    persist_path = persist_path or VECTORDB_PATH
    try:
        # Many versions of LangChain expose load_local and require embeddings instance
        return FAISS.load_local(
            persist_path, embeddings, allow_dangerous_deserialization=True
        )
    except Exception:
        # Attempt alternate load signature (some versions use persist_directory or load)
        try:
            return FAISS.load_local(persist_path, embeddings)  # type: ignore
        except Exception:
            # Could not load a real FAISS store — return None; caller will fallback to dummy
            return None


def get_qa_chain(persist_path: str | None = None):
    """
    Build and return a chain that:
    - loads / creates a retriever from the local vector store
    - constructs a prompt that supplies 'Documents' and the user 'Question'
    - sends the prompt to the LLM and returns the parsed string output

    Return: a 'chain-like' object that supports .invoke({"input": "<question>"})
    """
    persist_path = persist_path or VECTORDB_PATH
    vectordb = _load_vector_db(persist_path)

    # If vector DB failed to load, create a lightweight dummy FAISS DB in-memory
    if vectordb is None:
        print(
            "Warning: no FAISS vector DB found at the specified path. "
            "Creating a lightweight in-memory dummy retriever. "
            "This is suitable for demo/testing but not production."
        )

        # Create a minimal FAISS from tiny sample docs using our embeddings
        sample_texts = [
            "We offer internships and training programs. Contact HR for details.",
            "Yes — we provide EMI payment options for eligible courses.",
            "Payment plans and EMI depend on region and program. Please check terms.",
        ]
        # Some langchain versions accept from_texts(list[str], embedding=embeddings)
        try:
            vectordb = FAISS.from_texts(sample_texts, embeddings)  # type: ignore
        except Exception as e:
            # Last resort: raise error with guidance
            raise RuntimeError(
                "Unable to create in-memory FAISS store automatically. "
                "Please run create_vector_db() first. Error: " + str(e)
            )

    # Setup retriever
    retriever = vectordb.as_retriever()

    # Compose a tiny prompt template for chat LLMs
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

    # langchain >=0.1 style pipeline: retrieval -> prompt -> llm -> parser
    # We use a lambda to map chain inputs to prompt variables (both named 'input' -> question)
    retrieval_docs = (
        lambda x: x["input"]
    ) | retriever  # keep original intent-like chaining

    combine_docs_chain = (
        {"context": retrieval_docs, "question": lambda x: x["input"]}
        | prompt
        | llm
        | StrOutputParser()
    )

    # The pipeline is a "chain-like" object already; return it
    return combine_docs_chain


if __name__ == "__main__":
    # Example usage: uncomment to create vector DB, otherwise just test the chain
    # create_vector_db()
    chain = get_qa_chain()
    query = "Do you offer internships and EMI payments?"
    response = chain.invoke({"input": query})
    print("\nResponse:", response)
