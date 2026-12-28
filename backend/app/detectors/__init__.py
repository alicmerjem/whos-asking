from app.detectors.account import find_accounts
from app.detectors.card import find_cards
from app.detectors.email import find_emails
from app.detectors.jmbg import find_jmbgs
from app.detectors.person import find_lowercase_persons, find_persons
from app.detectors.phone import find_phones

# when 2 detectors find the same text, the earlier one wins
ALL_DETECTORS = [
    find_jmbgs,
    find_accounts,
    find_cards,
    find_emails,
    find_phones,
    find_persons,
    find_lowercase_persons,
]
