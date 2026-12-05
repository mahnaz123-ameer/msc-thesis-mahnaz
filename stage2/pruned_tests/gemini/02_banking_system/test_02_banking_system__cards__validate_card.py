import pytest
from cards import validate_card


def test_card_valid():
    cards = {
        "1234": {
            "active": True,
            "blocked": False
        }
    }
    result, message = validate_card(cards, "1234")
    assert result is True
    assert message == "Card valid"


def test_card_not_found():
    cards = {
        "1234": {
            "active": True,
            "blocked": False
        }
    }
    result, message = validate_card(cards, "9999")
    assert result is False
    assert message == "Card not found"


def test_card_not_active():
    cards = {
        "1234": {
            "active": False,
            "blocked": False
        }
    }
    result, message = validate_card(cards, "1234")
    assert result is False
    assert message == "Card is not active"


def test_card_blocked():
    cards = {
        "1234": {
            "active": True,
            "blocked": True
        }
    }
    result, message = validate_card(cards, "1234")
    assert result is False
    assert message == "Card is blocked"


def test_card_not_active_and_blocked():
    # If a card is both inactive and blocked, the inactive check usually comes first
    cards = {
        "1234": {
            "active": False,
            "blocked": True
        }
    }
    result, message = validate_card(cards, "1234")
    assert result is False
    assert message == "Card is not active"


def test_empty_cards_dictionary():
    cards = {}
    result, message = validate_card(cards, "1234")
    assert result is False
    assert message == "Card not found"
