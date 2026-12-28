import pytest

from app.detectors.email import find_emails
from app.detectors.match import Match


def test_finds_an_email_inside_a_sentence():
    message = "Pisite na emina.hodzic@example.com, hvala"
    assert find_emails(message) == [Match("EMAIL", "emina.hodzic@example.com", 10, 34)]


def test_leaves_out_the_period_after_an_email():
    found = find_emails("Moj mail je emina@example.com.")
    assert [match.text for match in found] == ["emina@example.com"]


@pytest.mark.parametrize("text", ["Vidimo se @ 5", "emina@example", "@example.com"])
def test_rejects_anything_else(text):
    assert find_emails(text) == []
