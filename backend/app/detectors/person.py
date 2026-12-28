from functools import cache

import spacy

from app.detectors.match import Match


def find_persons(message: str) -> list[Match]:
    return [
        Match("PERSON", found.text, found.start_char, found.end_char)
        for found in _load_model()(message).ents
        if found.label_ == "PER"
    ]


@cache
def _load_model() -> spacy.Language:
    return spacy.load("hr_core_news_sm")
