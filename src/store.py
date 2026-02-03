from embed import get_embedding
from vector_store import EndeeVectorStore

db = EndeeVectorStore()

documents = [
    "RAG uses retrieval augmented generation",
    "Vector databases store embeddings",
    "This project uses a local mock vector store"
]

for i, doc in enumerate(documents):
    embedding = get_embedding(doc)
    db.add(str(i), embedding, {"text": doc})

print("Documents stored successfully")
