
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

client = genai.Client(api_key=api_key)


def generate_answer(
    question: str,
    retrieved_chunks: list[dict],
    source_title: str = "Senate Regulation 4 (2025)"
) -> str:
    """
    Generate an answer using only retrieved university document passages.
    """

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if not retrieved_chunks:
        return (
        "I couldn't find enough information in the available "
        "university documents to answer that question.\n\n"
        "Disclaimer: UniGuide provides information from published "
        "university documents and is not official university advice."
    )

    # Prepare the retrieved passages for Gemini.
    context = ""

    for index, chunk in enumerate(retrieved_chunks, start=1):
        context += (
            f"\nPassage {index}\n"
            f"Source: {source_title}\n"
            f"Page: {chunk['page_number']}\n"
            f"Text: {chunk['text']}\n"
        )

    system_instruction = """
You are UniGuide, an assistant that answers questions about university policies.

STRICT RULES:

1. Answer using ONLY the supplied document passages.
2. Do not use your general knowledge or invent university policies.
3. If the passages do not contain enough information to answer,
   clearly say:
   "I couldn't find enough information in the available university documents to answer that question."
4. Do not guess or make assumptions.
5. Cite the source and page number for every factual claim.
   Use this format: [Senate Regulation 4 (2025), p. 5].
6. Only cite pages actually supplied in the passages.
7. If the document refers to another policy but does not explain its
   contents, make that limitation clear.
8. Keep answers clear and understandable to students.
9. End every answer with this disclaimer:

"Disclaimer: UniGuide provides information from published university
documents and is not official university advice."
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=f"""
University document passages:
{context}

Student question:
{question}
""",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.2
        )
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text.strip()
