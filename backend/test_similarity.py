
from app.embeddings import generate_embedding
from app.retriever import cosine_similarity


def main():
    query = "Can I submit my assignment after the deadline?"

    documents = [
        "Students must submit coursework before the published deadline.",
        "The university library opens at 8 AM.",
        "Students can access academic support services."
    ]

    query_embedding = generate_embedding(
        query,
        task_type="RETRIEVAL_QUERY"
    )

    print(f"Query: {query}\n")

    for document in documents:
        document_embedding = generate_embedding(
            document,
            task_type="RETRIEVAL_DOCUMENT"
        )

        score = cosine_similarity(
            query_embedding,
            document_embedding
        )

        print(f"Similarity: {score:.4f}")
        print(f"Document: {document}\n")


if __name__ == "__main__":
    main()
