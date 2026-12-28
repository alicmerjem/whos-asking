import pytest

from app.detectors.phone import find_phones


@pytest.mark.parametrize(
    "number",
    [
        "061123456",
        "061 123 456",
        "061/123-456",
        "+387 61 123 456",
        "0038761123456",
    ],
)
def test_same_number_in_any_format_has_one_key(number):
    [match] = find_phones(f"Zovite {number}, hvala")
    assert match.text == number
    assert match.key == "061123456"


@pytest.mark.parametrize("number", ["033 123 456", "060 123 4567"])
def test_finds_landlines_and_longer_mobile_numbers(number):
    [match] = find_phones(number)
    assert match.text == number


def test_does_not_swallow_the_amount_after_a_phone():
    [match] = find_phones("Dopuna za 061 123 456 50 KM")
    assert match.text == "061 123 456"


@pytest.mark.parametrize(
    "text",
    [
        "4111 1111 1111 1111",  # card
        "0101099170019",  # JMBG
        "061 123",  # too short
        "28.12.2026",  # date
    ],
)
def test_rejects_anything_else(text):
    assert find_phones(text) == []
