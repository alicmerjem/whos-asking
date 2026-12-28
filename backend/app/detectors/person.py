import re
from functools import cache

import spacy

from app.detectors.match import Match

WITHOUT_DIACRITICS = str.maketrans("čćđšž", "ccdsz")

LETTER = "[a-zčćđšž]"
LOWERCASE_NAME = re.compile(rf"\b{LETTER}{{3,}} {LETTER}{{2,}}i(?:ć(?:a|u|em)?|c)\b")


def find_persons(message: str) -> list[Match]:
    return [
        Match(
            "PERSON",
            found.text,
            found.start_char,
            found.end_char,
            key=_base_form(found.text),
        )
        for found in _load_model()(message).ents
        if found.label_ == "PER"
    ]


def find_lowercase_persons(message: str) -> list[Match]:
    return [
        Match(
            "PERSON",
            found.group(),
            found.start(),
            found.end(),
            key=_base_form(found.group()),
        )
        for found in LOWERCASE_NAME.finditer(message)
    ]


@cache
def _load_model() -> spacy.Language:
    return spacy.load("hr_core_news_sm")


def _base_form(name: str) -> str:
    words = name.lower().translate(WITHOUT_DIACRITICS).split()
    first_names, last_name = (words[:-1], words[-1]) if len(words) > 1 else (words, "")

    base_last_name = re.sub(r"ic(a|u|em)$", "ic", last_name)
    # bcs only mens last name changes
    ending = "a" if base_last_name == last_name else ""
    base_first_names = [re.sub(r"(a|e|i|u|om)$", ending, word) for word in first_names]
    return " ".join([*base_first_names, base_last_name]).strip()
