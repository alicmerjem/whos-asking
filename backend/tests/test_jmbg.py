import pytest

from app.detectors.jmbg import find_jmbgs, is_valid_jmbg
from app.detectors.match import Match


def test_accepts_a_correct_jmbg():
    assert is_valid_jmbg("0101099170019")


@pytest.mark.parametrize(
    "text",
    [
        "0101099170018",  # wrong check digit
        "3002099170011",  # correct check digit, but 30 February
        "01010991700",  # too short
        "01010991700AB",  # letters
        "",  # empty
    ],
)
def test_rejects_anything_else(text):
    assert not is_valid_jmbg(text)


def test_finds_a_jmbg_inside_a_sentence():
    message = "Moj JMBG je 0101099170019, hvala"
    assert find_jmbgs(message) == [Match("JMBG", "0101099170019", 12, 25)]


def test_finds_every_jmbg():
    found = find_jmbgs("Prvi je 0101099170019, a drugi 0101099170000.")
    assert [match.text for match in found] == ["0101099170019", "0101099170000"]


def test_ignores_a_jmbg_hidden_in_a_longer_number():
    assert find_jmbgs("Kartica 0101099170019123") == []


def test_finds_nothing_in_a_normal_message():
    assert find_jmbgs("Zdravo, treba mi pomoć") == []
