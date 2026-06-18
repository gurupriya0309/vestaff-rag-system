import pickle
from pathlib import Path

import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

from backend.config import (
    FAISS_INDEX_PATH,
    CHUNKS_PATH,
    EMBEDDING_MODEL,
    TOP_K
)

model = SentenceTransformer(
    EMBEDDING_MODEL
)

MAX_DISTANCE = 1.5


def vector_store_exists():

    return (
        Path(FAISS_INDEX_PATH).exists()
        and Path(CHUNKS_PATH).exists()
    )


def build_vector_store(chunks):

    embeddings = model.encode(
        chunks,
        show_progress_bar=True
    )

    embeddings = np.array(
        embeddings,
        dtype="float32"
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(embeddings)

    faiss.write_index(
        index,
        str(FAISS_INDEX_PATH)
    )

    with open(
        CHUNKS_PATH,
        "wb"
    ) as file:

        pickle.dump(
            chunks,
            file
        )

    return len(chunks)


def load_vector_store():

    index = faiss.read_index(
        str(FAISS_INDEX_PATH)
    )

    with open(
        CHUNKS_PATH,
        "rb"
    ) as file:

        chunks = pickle.load(file)

    return index, chunks


def retrieve_context(
    query: str,
    top_k: int = TOP_K
):

    index, chunks = load_vector_store()

    query_embedding = model.encode(
        [query]
    )

    query_embedding = np.array(
        query_embedding,
        dtype="float32"
    )

    distances, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for distance, idx in zip(
        distances[0],
        indices[0]
    ):

        if (
            idx < len(chunks)
            and distance <= MAX_DISTANCE
        ):
            results.append(
                chunks[idx]
            )

    return results