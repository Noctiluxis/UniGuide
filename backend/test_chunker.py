
from pathlib import Path

from app.pdf_processor import extract_pdf_pages
from app.chunker import chunk_pages


PDF_PATH = (
    Path(__file__).resolve().parent
    / "documents"
    / "Senate-Regulation-4-2025.pdf"
)


def main():
    pages = extract_pdf_pages(str(PDF_PATH))

    chunks = chunk_pages(pages, chunk_size=500, overlap=75)

    for i in range(len(chunks) - 1):
        current = chunks[i]
        following = chunks[i + 1]

        if current["page_number"] == following["page_number"]:
            current_words = current["text"].split()
            following_words = following["text"].split()

            print("\nOverlap check:")
            print("Previous chunk ends:", current_words[-20:])
            print("Next chunk starts:", following_words[:20])
            break

    print(f"Total pages: {len(pages)}")
    print(f"Total chunks: {len(chunks)}")

    for index, chunk in enumerate(chunks[:5], start=1):
        print(f"\n--- Chunk {index} ---")
        print(f"Source page: {chunk['page_number']}")
        print(f"Word count: {len(chunk['text'].split())}")
        print(chunk["text"][:300])


if __name__ == "__main__":
    main()
