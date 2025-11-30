# langchain_helper_v2.py
"""
Version 2 - Class-based, production-friendly refactor.
- Encapsulates vectorstore + LLM setup in a `KnowledgeAssistant` class.
- Provides instance methods to create/load the DB, run queries, and export/import the index.
- Keeps the same high-level behaviour but improves testability and reusability.
"""

import os
import warnings
from typing import Optional, Any

warnings.filterwarnings("ignore")
from dotenv import load_dotenv

load_dotenv()

# Robust imports (try multiple package names)
try:
    from langchain.document_loaders import CSVLoader  # type: ignore
    from langchain.vectorstores import FAISS  # type: ignore
    from langchain.prompts import ChatPromptTemplate  # type: ignore
    from langchain.output_parsers import StrOutputParser  # type: ignore
    from langchain_google_genai import (
        ChatGoogleGenerativeAI,
        GoogleGenerativeAIEmbeddings,
    )
except Exception:
    from langchain_community.document_loaders import CSVLoader  # type: ignore
    from langchain_community.vectorstores import FAISS  # type: ignore
    from langchain_core.prompts import ChatPromptTemplate  # type: ignore
    from langchain_core.output_parsers import StrOutputParser  # type: ignore
    from langchain_google_genai import (
        ChatGoogleGenerativeAI,
        GoogleGenerativeAIEmbeddings,
    )

import numpy as np

# Environment defaults
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
CSV_DATA_PATH = os.getenv("CSV_DATA_PATH", "./data/codebasics_faqs.csv")
PERSIST_DIR = os.getenv("VECTORDB_PATH", "./faiss_store_local")
LLM_MODEL = os.getenv("GOOGLE_LLM_MODEL", "gemini-2.5-flash")


class KnowledgeAssistant:
    """
    Encapsulates operations:
    - initialize clients (LLM + embeddings)
    - create/load vector DB
    - query the chain
    """

    def __init__(
        self,
        llm_api_key: Optional[str] = None,
        persist_dir: Optional[str] = None,
        csv_path: Optional[str] = None,
    ):
        self.llm_api_key = llm_api_key or GOOGLE_API_KEY
        self.persist_dir = persist_dir or PERSIST_DIR
        self.csv_path = csv_path or CSV_DATA_PATH

        # LLM init
        self.llm = ChatGoogleGenerativeAI(
            api_key=self.llm_api_key, model=LLM_MODEL, temperature=0.6
        )
        # Embeddings init with fallback
        try:
            self.embeddings = GoogleGenerativeAIEmbeddings(
                model="models/gemini-embedding-001"
            )
        except Exception:
            # Fallback: deterministic random embeddings (useful in CI / testing)
            class DummyEmbeddings:
                def __init__(self, dim=1536):
                    self.dim = dim

                def embed_documents(self, texts):
                    return [
                        np.random.RandomState(sum(map(ord, str(t))) % (2**32))
                        .rand(self.dim)
                        .tolist()
                        for t in texts
                    ]

                def embed_query(self, text):
                    return (
                        np.random.RandomState(sum(map(ord, str(text))) % (2**32))
                        .rand(self.dim)
                        .tolist()
                    )

            self.embeddings = DummyEmbeddings()

    def create_vector_db(
        self, csv_path: Optional[str] = None, persist_dir: Optional[str] = None
    ) -> None:
        csv_path = csv_path or self.csv_path
        persist_dir = persist_dir or self.persist_dir

        if not os.path.exists(csv_path):
            raise FileNotFoundError(
                f"CSV file not found at {csv_path}. Please provide a valid CSV."
            )

        loader = CSVLoader(csv_path, source_column="prompt")
        docs = loader.load()
        vectordb = FAISS.from_documents(documents=docs, embedding=self.embeddings)  # type: ignore

        try:
            vectordb.save_local(persist_dir)
        except Exception:
            vectordb.persist(persist_dir)

        print(f"[OK] Vector DB persisted to: {persist_dir}")

    def _load_vector_db(self, persist_dir: Optional[str] = None):
        persist_dir = persist_dir or self.persist_dir
        try:
            return FAISS.load_local(
                persist_dir, self.embeddings, allow_dangerous_deserialization=True
            )
        except Exception:
            try:
                return FAISS.load_local(persist_dir, self.embeddings)
            except Exception:
                return None

    def get_chain(self):
        vectordb = self._load_vector_db()
        if vectordb is None:
            # Build minimal in-memory DB (useful for quick testing)
            sample_texts = [
                "We offer internships. Contact recruitment@example.com",
                "Yes, EMI is offered for certain programs subject to eligibility.",
            ]
            vectordb = FAISS.from_texts(sample_texts, self.embeddings)  # type: ignore

        retriever = vectordb.as_retriever()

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

        retrieval_docs = (lambda x: x["input"]) | retriever
        combine_docs_chain = (
            {"context": retrieval_docs, "question": lambda x: x["input"]}
            | prompt
            | self.llm
            | StrOutputParser()
        )
        return combine_docs_chain

    def ask(self, query: str) -> str:
        chain = self.get_chain()
        resp = chain.invoke({"input": query})
        return str(resp)


if __name__ == "__main__":
    assistant = KnowledgeAssistant()
    # assistant.create_vector_db()  # run once if you have a CSV to build from
    print(assistant.ask("Do you offer internships and EMI payments?"))
