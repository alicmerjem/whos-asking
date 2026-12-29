import psycopg
from psycopg.rows import dict_row

from app.config import Settings
from app.detectors import ALL_DETECTORS

def find_customers(search: str) -> list[dict]:
    """Find customers by name, JMBG, phone, email or card number."""
    matches = [match for detect in ALL_DETECTORS for match in detect(search)]
    keys = [match.key or match.text for match in matches]
    return _query(
        """
        SELECT id, name, jmbg, phone, email
        FROM customers
        WHERE name_key = ANY(%(keys)s)
           OR jmbg = ANY(%(keys)s)
           OR email = ANY(%(keys)s)
           OR replace(phone, ' ', '') = ANY(%(keys)s)
           OR id IN (
               SELECT customer_id FROM cards
               WHERE replace(number, ' ', '') = ANY(%(keys)s)
           )
        ORDER BY id
        """,
        {"keys": keys},
    )


def get_cards(customer_id: int) -> list[dict]:
    return _query(
        """
        SELECT id, number, status, daily_limit
        FROM cards
        WHERE customer_id = %(customer_id)s
        ORDER BY id
        """,
        {"customer_id": customer_id},
    )


def get_transactions(card_id: int) -> list[dict]:
    """Return the card's 10 latest payments, newest first."""
    return _query(
        """
        SELECT created_at, merchant, amount, decline_reason
        FROM transactions
        WHERE card_id = %(card_id)s
        ORDER BY created_at DESC
        LIMIT 10
        """,
        {"card_id": card_id},
    )


def _query(sql: str, parameters: dict) -> list[dict]:
    with psycopg.connect(Settings().database_url, row_factory=dict_row) as connection:
        return connection.execute(sql, parameters).fetchall()