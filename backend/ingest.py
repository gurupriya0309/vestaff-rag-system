import fitz

from backend.chunker import chunk_text
from backend.config import (
    PDF_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)


def extract_text_from_pdf():

    doc = fitz.open(PDF_PATH)

    pages = []

    for page in doc:

        text = page.get_text()

        if text:
            pages.append(text)

    return "\n".join(pages)


def clean_text(text: str):

    text = text.replace("\n", " ")

    text = " ".join(text.split())

    return text


def process_document():

    text = extract_text_from_pdf()

    text = clean_text(text)

    chunks = chunk_text(
        text=text,
        chunk_size=CHUNK_SIZE,
        overlap=CHUNK_OVERLAP
    )

    return chunks