import re
from datetime import date

from app.detectors.match import Match

WEIGHTS = [7, 6, 5, 4, 3, 2, 7, 6, 5, 4, 3, 2]
THIRTEEN_DIGITS = re.compile(r"(?<!\d)\d{13}(?!\d)")


def find_jmbgs(message: str) -> list[Match]:
    matches = []
    for found in THIRTEEN_DIGITS.finditer(message):
        if is_valid_jmbg(found.group()):
            matches.append(Match("JMBG", found.group(), found.start(), found.end()))
    return matches


def is_valid_jmbg(text: str) -> bool:
    if len(text) != 13 or not (text.isascii() and text.isdigit()):
        return False

    digits = [int(char) for char in text]
    return _has_real_date(text) and _check_digit(digits[:12]) == digits[12]


def _has_real_date(text: str) -> bool:
    day, month, year = int(text[0:2]), int(text[2:4]), int(text[4:7])
    year += 1000 if year >= 900 else 2000
    try:
        date(year, month, day)
        return True
    except ValueError:
        return False


def _check_digit(first_twelve: list[int]) -> int:
    total = sum(digit * weight for digit, weight in zip(first_twelve, WEIGHTS))
    result = 11 - total % 11
    return 0 if result > 9 else result
