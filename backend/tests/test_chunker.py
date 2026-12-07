import pytest

from app.chunker import chunk_pages


def test_chunk_pages_splits_text_correctly():
    pages = [
        {
            "page_number": 1,
            "text": "alpha beta gamma delta epsilon zeta",
        }
    ]

    chunks = chunk_pages(
        pages,
        chunk_size=4,
        overlap=1,
    )

    assert len(chunks) == 2
    assert chunks[0]["text"] == "alpha beta gamma delta"
    assert chunks[1]["text"] == "delta epsilon zeta"


def test_chunk_pages_preserves_page_numbers():
    pages = [
        {"page_number": 2, "text": "alpha beta gamma"},
        {"page_number": 5, "text": "delta epsilon zeta"},
    ]

    chunks = chunk_pages(pages, chunk_size=10, overlap=2)

    assert chunks[0]["page_number"] == 2
    assert chunks[1]["page_number"] == 5


def test_chunk_pages_handles_empty_input():
    chunks = chunk_pages([], chunk_size=10, overlap=2)

    assert chunks == []


def test_chunk_pages_rejects_invalid_chunk_size():
    with pytest.raises(ValueError):
        chunk_pages([], chunk_size=0)


def test_chunk_pages_rejects_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_pages([], chunk_size=5, overlap=5)
