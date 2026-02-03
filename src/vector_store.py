class EndeeVectorStore:
    def __init__(self):
        self.store = {}

    def add(self, doc_id, embedding, metadata):
        self.store[doc_id] = {
            "embedding": embedding,
            "metadata": metadata
        }

    def similarity_search(self, query_embedding, k=1):
        return list(self.store.values())[:k]
