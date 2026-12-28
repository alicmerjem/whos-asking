from app.detectors import ALL_DETECTORS
from app.gateway import Gateway, Reply
from app.masker import Masker


def test_ai_sees_placeholders_and_user_sees_real_data():
    def fake_ai(message: str) -> str:
        return "[PERSON_1] je prešla limit."

    gateway = Gateway(Masker(ALL_DETECTORS), fake_ai)

    assert gateway.send("Emina Hodžić pita za karticu 4111 1111 1111 1111") == Reply(
        sent_to_ai="[PERSON_1] pita za karticu [CARD_1]",
        received_from_ai="[PERSON_1] je prešla limit.",
        answer="Emina Hodžić je prešla limit.",
    )


def test_ai_receives_only_the_masked_message():
    received = []

    def fake_ai(message: str) -> str:
        received.append(message)
        return "OK"

    Gateway(Masker(ALL_DETECTORS), fake_ai).send("Moj JMBG je 0101099170019")
    assert received == ["Moj JMBG je [JMBG_1]"]
