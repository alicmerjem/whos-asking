from collections.abc import Callable
from dataclasses import dataclass

from app.masker import Masker


@dataclass(frozen=True)
class Reply:
    sent_to_ai: str
    received_from_ai: str
    answer: str


class Gateway:
    def __init__(self, masker: Masker, ask_ai: Callable[[str], str]):
        self._masker = masker
        self._ask_ai = ask_ai

    def send(self, message: str) -> Reply:
        sent = self._masker.mask(message)
        received = self._ask_ai(sent)
        return Reply(sent, received, self._masker.unmask(received))
