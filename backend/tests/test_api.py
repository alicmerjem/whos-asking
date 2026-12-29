from fastapi.testclient import TestClient

from app.ai import AIUnavailableError
from app.main import app, get_ai


def post_message(message: str, ask_ai):
    app.dependency_overrides[get_ai] = lambda: ask_ai
    try:
        return TestClient(app).post("/api/chat", json={"message": message})
    finally:
        app.dependency_overrides.clear()


def test_chat_returns_every_version_of_the_answer():
    response = post_message("Moj JMBG je 0101099170019", lambda message: message)
    assert response.status_code == 200
    assert response.json() == {
        "sent_to_ai": "Moj JMBG je [JMBG_1]",
        "received_from_ai": "Moj JMBG je [JMBG_1]",
        "answer": "Moj JMBG je 0101099170019",
    }


def test_empty_message_is_rejected():
    assert post_message("", lambda message: message).status_code == 422


def test_ai_failure_is_reported():
    def broken_ai(message: str) -> str:
        raise AIUnavailableError

    assert post_message("Zdravo", broken_ai).status_code == 503
