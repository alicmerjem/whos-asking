import re

from app.detectors import ALL_DETECTORS
from app.detectors.card import find_cards
from app.detectors.email import find_emails
from app.detectors.jmbg import find_jmbgs
from app.detectors.match import Match
from app.masker import Masker


def find_words(message: str) -> list[Match]:
    return [
        Match("WORD", w.group(), w.start(), w.end())
        for w in re.finditer(r"\w+", message)
    ]


def test_replaces_every_jmbg():
    masked = Masker([find_jmbgs]).mask("Moj je 0101099170019, mamin 0101099170000.")
    assert masked == "Moj je [JMBG_1], mamin [JMBG_2]."


def test_same_value_keeps_its_placeholder():
    masker = Masker([find_jmbgs])
    assert masker.mask("Moj je 0101099170019") == "Moj je [JMBG_1]"
    assert masker.mask("Opet, 0101099170019") == "Opet, [JMBG_1]"


def test_unmask_brings_the_original_back():
    masker = Masker([find_jmbgs])
    masker.mask("Moj je 0101099170019")
    assert (
        masker.unmask("Kartica za [JMBG_1] je blokirana")
        == "Kartica za 0101099170019 je blokirana"
    )


def test_placeholder_1_is_not_confused_with_10():
    masker = Masker([find_words])
    message = "a b c d e f g h i j k"
    assert masker.unmask(masker.mask(message)) == message


def test_leaves_a_normal_message_alone():
    assert (
        Masker([find_jmbgs]).mask("Zdravo, treba mi pomoć") == "Zdravo, treba mi pomoć"
    )


def test_same_card_written_differently_keep_its_placeholder():
    masker = Masker([find_cards])
    assert masker.mask("Kartica 4111 1111 1111 1111") == "Kartica [CARD_1]"
    assert masker.mask("Kartica 4111111111111111") == "Kartica [CARD_1]"
    assert masker.unmask("[CARD_1]") == "4111 1111 1111 1111"


def test_similar_emails_are_different_people():
    masked = Masker([find_emails]).mask("ana-maric@example.com, anamaric@example.com")
    assert masked == "[EMAIL_1], [EMAIL_2]"


def test_email_ignores_upper_and_lower_case():
    masked = Masker([find_emails]).mask("Emina@example.com, emina@example.com")
    assert masked == "[EMAIL_1], [EMAIL_1]"


def test_number_found_by_two_detectors_is_masked_once():
    masker = Masker(ALL_DETECTORS)
    message = "Uplata na 9990001234503143"  # passes both the account and card checks
    assert masker.mask(message) == "Uplata na [ACCOUNT_1]"
    assert masker.unmask("Uplata na [ACCOUNT_1]") == message


def test_partly_overlapping_matches_never_leak():
    def find_start(message: str) -> list[Match]:
        return [Match("START", message[0:6], 0, 6)]

    def find_end(message: str) -> list[Match]:
        return [Match("END", message[4:10], 4, 10)]

    assert Masker([find_start, find_end]).mask("0123456789") == "[START_1][END_1]"


def test_masks_every_type_in_one_message():
    masker = Masker(ALL_DETECTORS)
    message = (
        "JMBG 0101099170019, račun 999-000-12345678-42, kartica 4111 1111 1111 1111, "
        "mail emina@example.com, telefon 061 123 456"
    )
    masked = masker.mask(message)
    assert masked == (
        "JMBG [JMBG_1], račun [ACCOUNT_1], kartica [CARD_1], "
        "mail [EMAIL_1], telefon [PHONE_1]"
    )
    assert masker.unmask(masked) == message


def test_same_person_keeps_one_placeholder_in_any_case():
    masker = Masker(ALL_DETECTORS)
    assert masker.mask("Emina Hodžić ima problem.") == "[PERSON_1] ima problem."
    assert masker.mask("Pomozi Emini Hodžić.") == "Pomozi [PERSON_1]."
