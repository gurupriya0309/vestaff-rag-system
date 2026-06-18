
# Vestaff RAG Project

1. Create virtual environment
2. pip install -r requirements.txt
3. Install Ollama and run:
   ollama pull mistral
   ollama serve
4. Place AWS_Customer_Agreement.pdf in data/
5. Run backend:
   uvicorn backend.main:app --reload
6. Open docs:
   http://localhost:8000/docs
7. Run frontend:
   streamlit run frontend/app.py
8. Call POST /ingest once before asking questions.
