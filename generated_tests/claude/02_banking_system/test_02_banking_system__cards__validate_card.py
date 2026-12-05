import pytest
from cards import validate_card


@pytest.fixture
def cards():
    return {
        "OK": {"active": True, "blocked": False},
        "INACTIVE": {"active": False, "blocked": False},
        "BLOCKED": {"active": True, "blocked": True},
        "BOTH": {"active": False, "blocked": True},
    }


def test_valid_card(cards):
    assert validate_card(cards, "OK") == (True, "Card valid")


def test_inactive_card(cards):
    assert validate_card(cards, "INACTIVE") == (False, "Card is not active")


def test_blocked_card(cards):
    assert validate_card(cards, "BLOCKED") == (False, "Card is blocked")


def test_inactive_checked_before_blocked(cards):
    assert validate_card(cards, "BOTH") == (False, "Card is not active")


def test_unknown_card(cards):
    assert validate_card(cards, "NOPE") == (False, "Card not found")


def test_empty_cards():
    assert validate_card({}, "OK") == (False, "Card not found")


def test_does_not_mutate(cards):
    before = {k: dict(v) for k, v in cards.items()}
    validate_card(cards, "OK")
    validate_card(cards, "BLOCKED")
    assert cards == before


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        validate_card({"C": {"blocked": False}}, "C")


def test_missing_blocked_key_raises():
    with pytest.raises(KeyError):
        validate_card({"C": {"active": True}}, "C")


def test_none_cards_raises():
    with pytest.raises(TypeError):
        validate_card(None, "C")
