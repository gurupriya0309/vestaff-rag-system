import time

from fastapi import FastAPI
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from backend.database import (
    engine,
    get_db
)

from backend.models import (
    Base,
    QueryLog
)

from backend.schemas import (
    AskRequest,
    AskResponse,
    IngestResponse
)

from backend.ingest import (
    process_document
)

from backend.rag import (
    build_vector_store,
    retrieve_context,
    vector_store_exists
)

from backend.ollama_client import (
    generate_answer
)

from backend.analytics import (
    get_analytics
)

from backend.utils import (
    answer_found
)

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Vestaff RAG System",
    version="1.0.0",
    description="RAG-based Question Answering System for AWS Customer Agreement"
)


@app.get("/")
def root():
    return {
        "message": "Vestaff RAG API Running",
        "version": "1.0.0"
    }


@app.post(
    "/ingest",
    response_model=IngestResponse
)
def ingest_document():

    try:

        chunks = process_document()

        chunk_count = build_vector_store(
            chunks
        )

        return {
            "message": "Document ingested successfully",
            "chunks_created": chunk_count
        }

    except FileNotFoundError:

        raise HTTPException(
            status_code=404,
            detail="AWS Customer Agreement PDF not found"
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Ingestion failed: {str(e)}"
        )


@app.post(
    "/ask",
    response_model=AskResponse
)
def ask_question(
    request: AskRequest,
    db: Session = Depends(get_db)
):

    if not request.query.strip():

        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty"
        )

    if not vector_store_exists():

        raise HTTPException(
            status_code=400,
            detail="Please run /ingest first"
        )

    try:

        start_time = time.time()

        sources = retrieve_context(
            request.query,
            top_k=1
        )

        if len(sources) == 0:

            answer = (
                "The answer is not available "
                "in the provided document."
            )

            context = ""

        else:
            context = "\n\n".join(sources)

            # Prevent huge prompts
            context = context[:2000]

            answer = generate_answer(question=request.query,context=context)
            if ("not available in the provided document" in answer.lower()):
                answer = ("The answer is not available in the provided document.")


        latency = (
            time.time() - start_time
        ) * 1000

        query_log = QueryLog(
            question=request.query,
            answer=answer,
            source_chunks=context,
            latency_ms=latency,
            answer_found=answer_found(
                answer
            )
        )

        db.add(query_log)

        db.commit()

        return {
            "answer": answer,
            "sources": [s[:300] for s in sources[:2]],
            "latency_ms": round(
                latency,
                2
            )
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Question answering failed: {str(e)}"
        )


@app.get("/analytics")
def analytics(
    db: Session = Depends(get_db)
):

    try:

        analytics_data = get_analytics(
            db
        )

        return analytics_data

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Analytics failed: {str(e)}"
        )


@app.get("/logs")
def get_logs(
    db: Session = Depends(get_db)
):

    try:

        logs = (
            db.query(QueryLog)
            .order_by(
                QueryLog.timestamp.desc()
            )
            .all()
        )

        return logs

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Log retrieval failed: {str(e)}"
        )


@app.delete("/logs")
def clear_logs(
    db: Session = Depends(get_db)
):

    try:

        db.query(QueryLog).delete()

        db.commit()

        return {
            "message": "All logs cleared successfully"
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Failed to clear logs: {str(e)}"
        )


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "Vestaff RAG API"
    }