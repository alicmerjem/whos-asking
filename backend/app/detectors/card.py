import re

from app.detectors.match import Match

SIXTEEN_DIGITS = re.compile(r"(?<!\d)\d{4}([ -]?)\d{4}\1\d{4}\1\d{4}(?!\d)")


def find_cards(message: str) -> list[Match]:
    matches = []
    for found in SIXTEEN_DIGITS.finditer(message):
        if _passes_luhn(found.group()):
            digits = re.sub(r"[ -]", "", found.group())
            matches.append(
                Match("CARD", found.group(), found.start(), found.end(), key=digits)
            )
    return matches


def _passes_luhn(text: str) -> bool:
    digits = [int(char) for char in text if char.isdigit()]
    total = 0
    for position, digit in enumerate(reversed(digits)):
        if position % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total % 10 == 0
