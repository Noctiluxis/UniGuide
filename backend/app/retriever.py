
import numpy as np
from app.embeddings import generate_embedding


def cosine_similarity(vector_a: list[float], vector_b: list[float]) -> float:
    a = np.array(vector_a)
    b = np.array(vector_b)

    if a.shape != b.shape:
        raise ValueError("Vectors must have the same dimensions.")

    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    if norm_a == 0 or norm_b == 0:
        raise ValueError("Vectors cannot have zero magnitude.")

    similarity = np.dot(a, b) / (norm_a * norm_b)

    return float(similarity)


def retrieve_relevant_chunks(
    query: str,
    chunks: list[dict],
    top_k: int = 3,
    min_similarity: float = 0.60
) -> list[dict]:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if not chunks:
        return []

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    query_embedding = generate_embedding(
        query,
        task_type="RETRIEVAL_QUERY"
    )

    results = []

    for chunk in chunks:
        chunk_embedding = chunk["embedding"]

        score = cosine_similarity(
            query_embedding,
            chunk_embedding
        )

        results.append({
            "text": chunk["text"],
            "page_number": chunk["page_number"],
            "similarity": score
        })

    results.sort(
        key=lambda result: result["similarity"],
        reverse=True
    )

    relevant_results = [
        result
        for result in results
        if result["similarity"] >= min_similarity
    ]

    return relevant_results[:top_k]
