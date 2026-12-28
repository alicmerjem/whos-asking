from dataclasses import dataclass


@dataclass(frozen=True)
class Match:
    kind: str
    text: str
    start: int
    end: int
