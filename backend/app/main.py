from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.answer_generator import generate_answer
from app.retriever import retrieve_relevant_chunks
from app.storage import load_chunks

app = FastAPI(
    title="UniGuide API",
    description="An AI-powered university policy assistant.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_PATH = BASE_DIR / "data" / "chunks.json"
DOCUMENTS_DIR = BASE_DIR / "documents"

app.mount(
    "/documents",
    StaticFiles(directory=DOCUMENTS_DIR),
    name="documents",
)

# Load the document chunks when the application starts.
try:
    chunks = load_chunks(CHUNKS_PATH)
except FileNotFoundError:
    chunks = []


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Welcome to UniGuide API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/ask")
def ask_question(request: QuestionRequest):
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty.",
        )

    if not chunks:
        raise HTTPException(
            status_code=503,
            detail="No university documents are currently available.",
        )

    try:
        retrieved_chunks = retrieve_relevant_chunks(
            request.question,
            chunks,
        )

        answer = generate_answer(
            request.question,
            retrieved_chunks,
        )

        sources = []
        seen_pages = set()

        for chunk in retrieved_chunks:
            page_number = chunk["page_number"]

            # Avoid displaying duplicate source cards for the same page.
            if page_number not in seen_pages:
                excerpt = chunk["text"][:240]

                if len(chunk["text"]) > 240:
                    excerpt += "..."

                sources.append(
                    {
                        "document_title": "Senate Regulation 4 (2025)",
                        "page_number": page_number,
                        "excerpt": excerpt,
                    }
                )

                seen_pages.add(page_number)

        return {
            "question": request.question,
            "answer": answer,
            "sources": sources,
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while generating the answer: {error}",
        )
