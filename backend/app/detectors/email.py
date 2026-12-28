import re

from app.detectors.match import Match

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def find_emails(message: str) -> list[Match]:
    return [
        Match("EMAIL", found.group(), found.start(), found.end())
        for found in EMAIL.finditer(message)
    ]
