
from pathlib import Path

from app.storage import load_chunks
from app.retriever import retrieve_relevant_chunks
from app.answer_generator import generate_answer


STORAGE_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "chunks.json"
)


def main():
    # 1. Load stored document chunks.
    chunks = load_chunks(STORAGE_PATH)

    print(f"Loaded {len(chunks)} document chunks.")

    # 2. Ask a question.
    question = question = "What does the regulation say about coursework extensions?"

    print(f"\nQuestion: {question}")

    # 3. Retrieve relevant passages.
    retrieved_chunks = retrieve_relevant_chunks(
        question,
        chunks,
        top_k=3
    )

    print("\nRelevant passages retrieved.")

    for index, chunk in enumerate(retrieved_chunks, start=1):
        print(
            f"Passage {index}: "
            f"Page {chunk['page_number']} "
            f"(similarity: {chunk['similarity']:.4f})"
        )

    # 4. Generate an answer using Gemini.
    print("\nGenerating answer...\n")

    answer = generate_answer(
        question,
        retrieved_chunks
    )

    print("=" * 60)
    print("UNIGUIDE ANSWER")
    print("=" * 60)
    print(answer)


if __name__ == "__main__":
    main()
