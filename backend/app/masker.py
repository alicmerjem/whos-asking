from collections import Counter
from collections.abc import Callable

from app.detectors.match import Match

Detector = Callable[[str], list[Match]]


class Masker:
    def __init__(self, detectors: list[Detector]):
        self._detectors = detectors
        self._placeholders: dict[str, str] = {}
        self._counts = Counter()

    def mask(self, message: str) -> str:
        matches = [match for detect in self._detectors for match in detect(message)]
        parts = []
        position = 0
        for match in sorted(matches, key=lambda match: match.start):
            parts.append(message[position : match.start])
            parts.append(self._placeholder_for(match))
            position = match.end
        parts.append(message[position:])
        return "".join(parts)

    def unmask(self, message: str) -> str:
        for original, placeholder in self._placeholders.items():
            message = message.replace(placeholder, original)
        return message

    def _placeholder_for(self, match: Match) -> str:
        if match.text not in self._placeholders:
            self._counts[match.kind] += 1
            self._placeholders[match.text] = (
                f"[{match.kind}_{self._counts[match.kind]}]"
            )
        return self._placeholders[match.text]
