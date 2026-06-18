import ollama

from backend.config import OLLAMA_MODEL

SYSTEM_PROMPT = """
You are a legal document assistant.

Answer ONLY using the supplied context.

Keep answers concise (1-3 sentences maximum).

If the answer is not available in the context,
reply exactly:

"The answer is not available in the provided document."

Do not hallucinate.
"""


def generate_answer(question: str, context: str):

    prompt = f"""
Context:
{context}

Question:
{question}

Give a short answer.
"""

    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "num_predict": 50,      # reduce output length
            "temperature": 0
        }
    )

    return response["message"]["content"]