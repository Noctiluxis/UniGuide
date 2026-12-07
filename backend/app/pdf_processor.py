
import pymupdf


def extract_pdf_pages(file_path: str) -> list[dict]:
    """
    Extract text from a PDF, preserving page numbers.

    Args:
        file_path: Path to the PDF document.

    Returns:
        A list of dictionaries containing page numbers and text.
    """

    pages = []

    with pymupdf.open(file_path) as document:

        for page_number, page in enumerate(document, start=1):

            text = page.get_text("text").strip()

            if not text:
                continue

            pages.append({
                "page_number": page_number,
                "text": text
            })

    return pages
