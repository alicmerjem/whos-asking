import pytest

from app.detectors.account import find_accounts


@pytest.mark.parametrize(
    "number",
    [
        "9990001234567842",
        "999-000-12345678-42",
        "9990 0012 3456 7842",
        "BA399990001234567842",
        "BA39 9990 0012 3456 7842",
    ],
)
def test_same_account_in_any_format_has_one_key(number):
    [match] = find_accounts(f"Uplata na {number}, hvala")
    assert match.text == number
    assert match.key == "9990001234567842"


@pytest.mark.parametrize(
    "text",
    [
        "9990001234567843",  # wrong check digits
        "4111 1111 1111 1111",  # card
        "99900012345678421",  # 17 digits
    ],
)
def test_rejects_anything_else(text):
    assert find_accounts(text) == []
