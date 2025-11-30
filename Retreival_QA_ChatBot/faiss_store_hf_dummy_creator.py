"""
faiss_store_hf_dummy_creator.py

Creates a dummy FAISS-like placeholder that your helper will accept.
This script is useful when viewers want to run the demo without creating a
real FAISS index (which requires embeddings & CPU time).

What it does:
- Creates a small folder ./faiss_store_local containing a serialized placeholder file
  named 'placeholder_meta.pkl' and a tiny 'docs.txt'.
- The helper code will detect missing/invalid FAISS and create an in-memory FAISS for demo.
- If you prefer a real FAISS index, run create_vector_db() instead.

How to run:
    python faiss_store_hf_dummy_creator.py
"""

import os
import pickle
from datetime import datetime

OUT_DIR = os.getenv("VECTORDB_PATH", "./faiss_store_local")
os.makedirs(OUT_DIR, exist_ok=True)

payload = {
    "placeholder": True,
    "created_at": datetime.utcnow().isoformat() + "Z",
    "notes": "This is a dummy placeholder for faiss_store. Replace with a real FAISS index by running create_vector_db().",
    "example_docs": [
        {
            "id": "1",
            "text": "We offer internships and training programs. Contact HR for details.",
        },
        {
            "id": "2",
            "text": "Yes — EMI payment options may be available depending on program and region.",
        },
    ],
}

pkl_path = os.path.join(OUT_DIR, "placeholder_meta.pkl")
with open(pkl_path, "wb") as f:
    pickle.dump(payload, f)

# Also write a small human-readable file
with open(os.path.join(OUT_DIR, "README_PLACEHOLDER.txt"), "w", encoding="utf-8") as fh:
    fh.write(
        "This directory contains a placeholder FAISS payload created by faiss_store_hf_dummy_creator.py\n\n"
        "To create a real FAISS index, use langchain_helper.create_vector_db() with your CSV dataset.\n"
    )

print(f"Dummy placeholder created at {pkl_path}")
print(
    "Note: This is a convenience file. The helper will auto-create an in-memory FAISS if needed."
)
