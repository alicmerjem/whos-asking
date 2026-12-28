import re

from app.detectors.match import Match

BOSNIAN_PHONE = re.compile(
    r"(?<!\d)(?:(?:\+|00)387[ /.-]?|0)[3-6]\d(?:[ /.-]?\d){6}\d?(?!\d)"
)


def find_phones(message: str) -> list[Match]:
    return [
        Match(
            "PHONE",
            found.group(),
            found.start(),
            found.end(),
            key=_local_form(found.group()),
        )
        for found in BOSNIAN_PHONE.finditer(message)
    ]


def _local_form(number: str) -> str:
    digits = re.sub(r"\D", "", number)
    return re.sub(r"^(00)?387", "0", digits)
