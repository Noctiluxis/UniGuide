
from app.embeddings import generate_embedding


def main():
    sample_text = "Students must submit coursework before the published deadline."

    embedding = generate_embedding(
        sample_text,
        task_type="RETRIEVAL_DOCUMENT"
    )

    print("Embedding generated successfully!")
    print(f"Number of dimensions: {len(embedding)}")
    print(f"First 10 values: {embedding[:10]}")


if __name__ == "__main__":
    main()
