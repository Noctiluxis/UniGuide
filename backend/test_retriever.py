
from pathlib import Path

from app.pdf_processor import extract_pdf_pages
from app.chunker import chunk_pages
from app.embeddings import generate_embedding
from app.retriever import retrieve_relevant_chunks
from app.storage import save_chunks, load_chunks


PDF_PATH = (
    Path(__file__).resolve().parent
    / "documents"
    / "Senate-Regulation-4-2025.pdf"
)

STORAGE_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "chunks.json"
)


def main():
    # Load previously processed chunks if available.
    if STORAGE_PATH.exists():
        print("Loading previously stored document embeddings...")
        chunks = load_chunks(STORAGE_PATH)

    else:
        print("Processing PDF for the first time...")

        pages = extract_pdf_pages(str(PDF_PATH))

        chunks = chunk_pages(
            pages,
            chunk_size=500,
            overlap=75
        )

        # Generate document embeddings.
        for index, chunk in enumerate(chunks, start=1):
            print(f"Embedding chunk {index}/{len(chunks)}...")

            chunk["embedding"] = generate_embedding(
                chunk["text"],
                task_type="RETRIEVAL_DOCUMENT"
            )

        # Save chunks and embeddings.
        save_chunks(chunks, STORAGE_PATH)

        print("Document embeddings saved successfully!")

    # Ask a question.
    question = "What happens if a student submits coursework late?"

    results = retrieve_relevant_chunks(
        question,
        chunks,
        top_k=3
    )

    print(f"\nQuestion: {question}\n")

    for rank, result in enumerate(results, start=1):
        print(f"--- Result {rank} ---")
        print(f"Similarity: {result['similarity']:.4f}")
        print(f"Page: {result['page_number']}")
        print(f"Text: {result['text'][:500]}\n")


if __name__ == "__main__":
    main()
