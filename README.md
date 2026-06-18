# Vestaff RAG System

## Overview

Vestaff RAG System is a Retrieval-Augmented Generation (RAG) application developed to answer questions based on the AWS Customer Agreement document. The system combines semantic search using FAISS and Sentence Transformers with a locally hosted Mistral model through Ollama to provide accurate, document-grounded responses.

The application consists of:

* FastAPI backend for document ingestion, question answering, analytics, and logging
* FAISS vector database for semantic retrieval
* SQLite database for query analytics
* Streamlit frontend for chat and analytics visualization

---

## Technology Stack

| Component      | Technology       |
| -------------- | ---------------- |
| Backend        | FastAPI          |
| Frontend       | Streamlit        |
| Embeddings     | all-MiniLM-L6-v2 |
| Vector Store   | FAISS            |
| LLM            | Ollama (Mistral) |
| Database       | SQLite           |
| PDF Processing | PyMuPDF          |

---

## Project Structure

```text
vestaff-rag-system/
│
├── backend/
│   ├── main.py
│   ├── rag.py
│   ├── ingest.py
│   ├── ollama_client.py
│   ├── analytics.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── config.py
│   └── utils.py
│
├── frontend/
│   ├── app.py
│   └── pages/
│       ├── Chat.py
│       └── Analytics.py
│
├── data/
│   └── AWS_Customer_Agreement.pdf
│
├── report/
│   └── RAG_Report.docx
│
├── requirements.txt
└── README.md
```

---

## Setup Instructions

### Clone Repository

```bash
git clone https://github.com/gurupriya0309/vestaff-rag-system.git
cd vestaff-rag-system
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Ollama

```bash
ollama run mistral
```

### Run Backend

```bash
uvicorn backend.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger API Docs:

```text
http://127.0.0.1:8000/docs
```

### Run Frontend

Open a new terminal:

```bash
streamlit run frontend/app.py
```

---

## API Endpoints

### POST /ingest

Processes the AWS Customer Agreement PDF and creates embeddings in FAISS.

### POST /ask

Accepts a question and returns a document-grounded answer.

### GET /analytics

Returns usage analytics and performance metrics.

### GET /logs

Returns all stored query logs.

### DELETE /logs

Clears all stored query logs.

### GET /health

Checks service health status.

---

## Architecture Overview

```text
User
  │
  ▼
Streamlit Frontend
  │
  ▼
FastAPI Backend
  │
  ├── PDF Processing (PyMuPDF)
  ├── Chunking
  ├── Embedding Generation
  ├── FAISS Retrieval
  ├── Ollama (Mistral)
  └── SQLite Logging
```

---

## Design Decisions

### Chunk Size

* Chunk Size: 250 characters
* Overlap: 50 characters

This configuration balances retrieval accuracy and response relevance while keeping prompts compact.

### Embedding Model

The all-MiniLM-L6-v2 model was selected because it is lightweight, fast, and suitable for semantic similarity tasks.

### Vector Database

FAISS was chosen because it is efficient, open source, and works entirely locally.

### LLM Selection

Mistral running through Ollama enables completely local inference without requiring external API calls.

### Retrieval Strategy

Top-K retrieval is set to 1 to ensure only the most relevant document chunk is supplied to the language model.

---

## Analytics Features

The system tracks:

* Total Queries
* Average Latency
* Success Rate
* Query History
* Most Frequent Questions

Analytics are stored using SQLite and visualized through Streamlit.

---

## Demo

The demonstration video shows:

1. Document ingestion
2. Question answering
3. Handling out-of-scope queries
4. Analytics dashboard visualization

---

## Author

Gurupriya K

B.Tech Computer Science and Engineering (AI & DS)

SASTRA University
