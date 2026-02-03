import streamlit as st
import numpy as np

# -------------------------------
# Simple embedding (NO external files)
# -------------------------------
def get_embedding(text):
    np.random.seed(abs(hash(text)) % (10**8))
    return np.random.rand(384)

# -------------------------------
# Simple in-memory vector store
# -------------------------------
class SimpleVectorStore:
    def __init__(self):
        self.data = []

    def add(self, text, embedding):
        self.data.append((text, embedding))

    def search(self, query_embedding, top_k=3):
        def cosine(a, b):
            return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

        scored = [
            (text, cosine(query_embedding, emb))
            for text, emb in self.data
        ]
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:top_k]

# -------------------------------
# App UI
# -------------------------------
st.set_page_config(page_title="RAG using Endee", layout="centered")
st.title(" RAG Demo (Endee-style)")
st.write("Simple semantic search interface")

db = SimpleVectorStore()

docs = [
    "RAG combines retrieval with generation",
    "Vector databases store embeddings",
    "Endee is used as a vector database",
    "Semantic search finds similar meaning"
]

for d in docs:
    db.add(d, get_embedding(d))

query = st.text_input("Ask something:")

if st.button("Search"):
    if query.strip() == "":
        st.warning("Enter a question")
    else:
        q_emb = get_embedding(query)
        results = db.search(q_emb)

        st.subheader("Top Results")
        for text, score in results:
            st.write(f"**{text}**  (score: {score:.3f})")
