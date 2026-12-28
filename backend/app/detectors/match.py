from dataclasses import dataclass, field


@dataclass(frozen=True)
class Match:
    kind: str
    text: str
    start: int
    end: int
    key: str | None = field(default=None, compare=False)
