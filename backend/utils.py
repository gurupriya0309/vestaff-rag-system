from datetime import datetime

UNANSWERED_PHRASES = [
    "not available in the provided document",
    "cannot be found in the provided context",
    "not mentioned in the provided document",
    "the document does not contain",
    "the provided context does not contain"
]


def current_timestamp():

    return datetime.utcnow()


def answer_found(answer):

    answer = answer.lower()

    for phrase in UNANSWERED_PHRASES:

        if phrase in answer:

            return False

    return True