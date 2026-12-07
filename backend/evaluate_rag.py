from pathlib import Path

from app.retriever import retrieve_relevant_chunks
from app.storage import load_chunks

DATA_PATH = Path(__file__).resolve().parent / "data" / "chunks.json"

EVALUATION_CASES = [
    {
        "question": "Can I submit after the deadline?",
        "expected_pages": {2, 5},
    },
    {
        "question": "When should I submit an exceptional circumstances case?",
        "expected_pages": {5},
    },
    {
        "question": "What time does the university library close?",
        "expected_pages": set(),
    },
]


def main():
    chunks = load_chunks(DATA_PATH)

    print(f"Loaded {len(chunks)} document chunks.")
    print("\nStarting retrieval evaluation...\n")

    supported_results = []
    unsupported_results = []

    for case in EVALUATION_CASES:
        question = case["question"]
        expected_pages = case["expected_pages"]

        results = retrieve_relevant_chunks(
            question,
            chunks,
            top_k=3,
            min_similarity=0.60,
        )

        retrieved_pages = {result["page_number"] for result in results}

        print(f"Question: {question}")

        if expected_pages:
            passed = bool(expected_pages & retrieved_pages)
            supported_results.append(passed)

            print(f"Expected pages: {sorted(expected_pages)}")
            print(f"Retrieved pages: {sorted(retrieved_pages)}")
            print(f"Result: {'PASS' if passed else 'FAIL'}")
        else:
            passed = len(results) == 0
            unsupported_results.append(passed)

            print(f"Retrieved pages: {sorted(retrieved_pages)}")
            print(
                "Result: "
                + (
                    "PASS - correctly rejected"
                    if passed
                    else "FAIL - retrieved potentially irrelevant content"
                )
            )

        for result in results:
            print(
                f"  Page {result['page_number']} "
                f"(similarity: {result['similarity']:.4f})"
            )

        print("-" * 55)

    print("\nEVALUATION SUMMARY")

    if supported_results:
        hits = sum(supported_results)
        total = len(supported_results)
        print(f"Supported question retrieval: {hits}/{total}")

    if unsupported_results:
        rejected = sum(unsupported_results)
        total = len(unsupported_results)
        print(f"Unsupported question rejection: {rejected}/{total}")


if __name__ == "__main__":
    main()
