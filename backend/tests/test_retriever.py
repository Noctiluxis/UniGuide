import pytest

from app.retriever import cosine_similarity


def test_identical_vectors_have_similarity_one():
    vector = [1, 2, 3]

    result = cosine_similarity(vector, vector)

    assert result == pytest.approx(1.0)


def test_opposite_vectors_have_similarity_negative_one():
    vector_a = [1, 0]
    vector_b = [-1, 0]

    result = cosine_similarity(vector_a, vector_b)

    assert result == pytest.approx(-1.0)


def test_perpendicular_vectors_have_similarity_zero():
    vector_a = [1, 0]
    vector_b = [0, 1]

    result = cosine_similarity(vector_a, vector_b)

    assert result == pytest.approx(0.0)


def test_mismatched_vectors_raise_error():
    with pytest.raises(ValueError):
        cosine_similarity([1, 2], [1, 2, 3])


def test_zero_vectors_raise_error():
    with pytest.raises(ValueError):
        cosine_similarity([0, 0], [1, 2])


def test_retrieval_ranks_relevant_chunks(monkeypatch):
    from app import retriever

    monkeypatch.setattr(
        retriever,
        "generate_embedding",
        lambda query, task_type: [1, 0, 0],
    )

    chunks = [
        {
            "text": "Library opening hours",
            "page_number": 2,
            "embedding": [0, 1, 0],
        },
        {
            "text": "Coursework submission deadlines",
            "page_number": 5,
            "embedding": [1, 0, 0],
        },
    ]

    results = retriever.retrieve_relevant_chunks(
        "When is coursework due?",
        chunks,
    )

    assert len(results) == 1
    assert results[0]["text"] == "Coursework submission deadlines"


def test_retrieval_respects_similarity_threshold(monkeypatch):
    from app import retriever

    monkeypatch.setattr(
        retriever,
        "generate_embedding",
        lambda query, task_type: [1, 0, 0],
    )

    chunks = [
        {
            "text": "Relevant passage",
            "page_number": 1,
            "embedding": [1, 0, 0],
        },
        {
            "text": "Irrelevant passage",
            "page_number": 2,
            "embedding": [0, 1, 0],
        },
    ]

    results = retriever.retrieve_relevant_chunks(
        "Test question",
        chunks,
        min_similarity=0.6,
    )

    assert len(results) == 1
    assert results[0]["text"] == "Relevant passage"


def test_retrieval_respects_top_k(monkeypatch):
    from app import retriever

    monkeypatch.setattr(
        retriever,
        "generate_embedding",
        lambda query, task_type: [1, 0, 0],
    )

    chunks = [
        {
            "text": f"Passage {i}",
            "page_number": i,
            "embedding": [1, 0, 0],
        }
        for i in range(5)
    ]

    results = retriever.retrieve_relevant_chunks(
        "Test question",
        chunks,
        top_k=2,
    )

    assert len(results) == 2


def test_retrieval_handles_empty_chunks():
    from app.retriever import retrieve_relevant_chunks

    results = retrieve_relevant_chunks("Test question", [])

    assert results == []


def test_retrieval_rejects_empty_query():
    from app.retriever import retrieve_relevant_chunks

    with pytest.raises(ValueError):
        retrieve_relevant_chunks("", [])


def test_retrieval_rejects_invalid_top_k():
    from app.retriever import retrieve_relevant_chunks

    with pytest.raises(ValueError):
        retrieve_relevant_chunks("Test question", [], top_k=0)
