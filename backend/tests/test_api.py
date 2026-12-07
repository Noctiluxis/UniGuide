from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_ask_rejects_empty_question():
    response = client.post(
        "/ask",
        json={"question": "   "},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Question cannot be empty."


def test_ask_rejects_missing_question():
    response = client.post(
        "/ask",
        json={},
    )

    assert response.status_code == 422


def test_ask_rejects_invalid_question_type():
    response = client.post(
        "/ask",
        json={"question": 123},
    )

    assert response.status_code == 422


from app import main as main_module


def test_ask_returns_answer_and_sources(monkeypatch):
    fake_chunks = [
        {
            "text": "Coursework must be submitted before the deadline.",
            "page_number": 5,
        }
    ]

    monkeypatch.setattr(main_module, "chunks", fake_chunks)

    monkeypatch.setattr(
        main_module,
        "retrieve_relevant_chunks",
        lambda question, chunks: fake_chunks,
    )

    monkeypatch.setattr(
        main_module,
        "generate_answer",
        lambda question, retrieved_chunks: (
            "Coursework must be submitted before the deadline."
        ),
    )

    response = client.post(
        "/ask",
        json={"question": "When is coursework due?"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["question"] == "When is coursework due?"
    assert "deadline" in data["answer"]
    assert len(data["sources"]) == 1
    assert data["sources"][0]["page_number"] == 5


def test_ask_returns_503_when_no_documents_available(monkeypatch):
    monkeypatch.setattr(main_module, "chunks", [])

    response = client.post(
        "/ask",
        json={"question": "When is coursework due?"},
    )

    assert response.status_code == 503
    assert "No university documents" in response.json()["detail"]
