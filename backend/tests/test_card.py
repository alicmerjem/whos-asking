import pytest

from app.detectors.card import find_cards
from app.detectors.match import Match


@pytest.mark.parametrize(
    "number",
    ["4111111111111111", "4111 1111 1111 1111", "5555-5555-5555-4444"],
)
def test_finds_cards_in_every_common_format(number):
    assert find_cards(number) == [Match("CARD", number, 0, len(number))]


def test_does_not_swallow_the_amount_after_a_card():
    found = find_cards("Kartica 4111 1111 1111 1111 500 KM")
    assert [match.text for match in found] == ["4111 1111 1111 1111"]


@pytest.mark.parametrize(
    "text",
    [
        "4111 1111 1111 1112",  # wrong check digit
        "4111 1111-1111 1111",  # mixed separators
        "41111111111111110",  # 17 digits
    ],
)
def test_rejects_anything_else(text):
    assert find_cards(text) == []
