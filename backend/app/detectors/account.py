import re

from app.detectors.match import Match

BOSNIAN_ACCOUNT = re.compile(
    r"(?<!\w)(?:BA39 ?)?"
    r"(?:\d{4}([ -]?)\d{4}\1\d{4}\1\d{4}|\d{3}([ -])\d{3}\2\d{8}\2\d{2})"
    r"(?!\d)",
    re.IGNORECASE,
)


def find_accounts(message: str) -> list[Match]:
    matches = []
    for found in BOSNIAN_ACCOUNT.finditer(message):
        number = re.sub(r"\D", "", found.group())[-16:]
        if int(number) % 97 == 1:
            matches.append(
                Match("ACCOUNT", found.group(), found.start(), found.end(), key=number)
            )
    return matches
