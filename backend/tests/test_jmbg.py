import pytest

from app.detectors.jmbg import is_valid_jmbg

def test_accepts_a_correct_jmbg():
    assert is_valid_jmbg("0101099170019")

@pytest.mark.parametrize("text", [
    "0101099170018",  # wrong check digit
    "3002099170011",  # correct check digit, but 30 February
    "01010991700",    # too short
    "01010991700AB",  # letters
    "",               # empty
])

def test_rejects_anything_else(text):
    assert not is_valid_jmbg(text)