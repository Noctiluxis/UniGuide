
def chunk_pages(
    pages: list[dict],
    chunk_size: int = 500,
    overlap: int = 75
) -> list[dict]:
    """
    Split extracted PDF pages into smaller text chunks.

    Each chunk retains its source page number.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size")

    chunks = []

    for page in pages:
        words = page["text"].split()

        start = 0

        while start < len(words):
            end = min(start + chunk_size, len(words))

            chunk_text = " ".join(words[start:end])

            chunks.append({
                "page_number": page["page_number"],
                "text": chunk_text
            })

            if end == len(words):
                break

            start = end - overlap

    return chunks
