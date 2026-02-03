# RAG Demo using Endee (Vector Search)

 Project Overview
This project demonstrates a simple **Retrieval Augmented Generation (RAG)** / **Semantic Search** system using an Endee-style vector database.  
Users can enter a query, and the system retrieves the most semantically relevant documents based on vector similarity.

The project is built as a lightweight web interface using **Streamlit**, making it easy to interact with the vector search functionality.

---

 Problem Statement
Traditional keyword-based search fails to understand semantic meaning.  
This project solves that by:
- Converting text into embeddings
- Storing embeddings in a vector store
- Retrieving the most relevant documents using similarity search

---

 Use Case Demonstrated
-  Semantic Search  
-  RAG-style retrieval workflow  
-  Vector search as the core component  

System Design / Technical Approach
1. Input text is converted into embeddings
2. Embeddings are stored in a vector database (Endee-style)
3. User queries are embedded and compared using similarity search
4. Top relevant results are displayed in the UI



 How Endee is Used
Endee acts as the **vector database layer**, responsible for:
- Storing embeddings
- Performing similarity search
- Returning ranked results based on semantic relevance

(This demo uses an Endee-style vector workflow suitable for local execution.)

---

 Project Structure
 rag-using-endee
├── app.py # Streamlit web interface
├── requirements.txt # Python dependencies
├── README.md # Project documentation
└── src
├── embed.py # Embedding logic
├── store.py # Vector storage and search
└── init.py
## Setup and Execution Instructions

### 1. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate

2. Install dependencies
pip install -r requirements.txt

3. Run the application
streamlit run app.py

4. Open in browser
http://localhost:8501

Output

Users can enter a query

Top semantically relevant results are displayed with similarity scores
