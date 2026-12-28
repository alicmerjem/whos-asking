import pytest

from app.detectors.person import find_lowercase_persons, find_persons


@pytest.mark.parametrize(
    ("message", "name"),
    [
        ("Emina Hodžić je prešla dnevni limit.", "Emina Hodžić"),
        ("Zašto je Emini Hodžić odbijena kartica?", "Emini Hodžić"),
        ("Razgovarala sam sa Eminom Hodžić jučer.", "Eminom Hodžić"),
        ("Provjeri račun Amara Begića.", "Amara Begića"),
        ("Zasto je Emini Hodzic odbijena kartica?", "Emini Hodzic"),
    ],
)
def test_finds_names_in_different_cases(message, name):
    assert [match.text for match in find_persons(message)] == [name]


@pytest.mark.parametrize(
    "message",
    ["Kada stiže nova kartica?", "Podigla sam novac u Sarajevu na bankomatu."],
)
def test_finds_nothing_without_a_name(message):
    assert find_persons(message) == []


@pytest.mark.parametrize(
    ("message", "name"),
    [
        ("zdravo ja sam lejla softic i ne radi mi kartica", "lejla softic"),
        ("zašto je emini hodžić odbijena kartica?", "emini hodžić"),
        ("provjeri račun amara begića", "amara begića"),
    ],
)
def test_finds_names_in_lowercase(message, name):
    assert [match.text for match in find_lowercase_persons(message)] == [name]


@pytest.mark.parametrize(
    "message",
    ["kada stiže nova kartica", "blokirajte visa karticu", "ja sam nova klijentica"],
)
def test_ordinary_words_are_not_lowercase_names(message):
    assert find_lowercase_persons(message) == []


def keys(*names: str) -> set[str | None]:
    return {find_persons(f"Klijent je {name}.")[0].key for name in names}


def test_same_person_in_any_case_has_one_key():
    assert keys("Emina Hodžić", "Emini Hodžić", "Eminom Hodžić", "Emini Hodzic") == {
        "emina hodzic"
    }
    assert keys("Amar Begić", "Amara Begića", "Amaru Begiću") == {"amar begic"}


def test_similar_names_are_different_people():
    assert keys("Emin Hodžić") != keys("Emina Hodžić")
