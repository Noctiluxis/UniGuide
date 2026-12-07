
from pathlib import Path

from app.pdf_processor import extract_pdf_pages


# Resolve the documents folder relative to this test file.
PDF_PATH = Path(__file__).resolve().parent / "documents" / "Senate-Regulation-4-2025.pdf"


def main():
    if not PDF_PATH.is_file():
        raise FileNotFoundError(
            f"PDF not found at: {PDF_PATH}"
        )

    pages = extract_pdf_pages(str(PDF_PATH))

    print(f"Pages containing text: {len(pages)}")

    for page in pages[:3]:
        print(f"\n--- Page {page['page_number']} ---")
        print(page["text"][:500])


if __name__ == "__main__":
    main()
