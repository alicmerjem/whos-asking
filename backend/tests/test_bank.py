import psycopg
import pytest

from app.bank import find_customers, get_cards, get_transactions
from app.config import Settings

@pytest.fixture(autouse=True)
def require_database():
    try:
        psycopg.connect(Settings().database_url, connect_timeout=2).close()
    except psycopg.OperationalError:
        pytest.skip("the database is not running: docker compose up -d")


@pytest.mark.parametrize(
    "search",
    [
        "Emina Hodžić",
        "Emini Hodžić",
        "emini hodzic",
        "1503099175120",
        "+387 61 000 001",
        "Emina.Hodzic@example.com",
        "4111-1111-1111-1111",
    ],
)
def test_finds_a_customer_by_any_detail(search):
    assert [customer["name"] for customer in find_customers(search)] == ["Emina Hodžić"]


def test_unknown_customer_is_not_found():
    assert find_customers("Nedim Kurtović") == []


def test_shows_why_a_payment_was_declined():
    [customer] = find_customers("Emina Hodžić")
    [card] = get_cards(customer["id"])
    latest = get_transactions(card["id"])[0]
    assert card["daily_limit"] == 500
    assert latest["amount"] == 620
    assert latest["decline_reason"] == "over the daily limit"