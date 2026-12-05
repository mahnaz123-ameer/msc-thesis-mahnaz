import pytest
from cards import unblock_card


def test_unblock_card_success():
    # Normal case: card exists and is blocked
    cards = {
        "1234-5678-9012-3456": {"blocked": True, "balance": 100}
    }
    success, message = unblock_card(cards, "1234-5678-9012-3456")
    
    assert success is True
    assert message == "Card unblocked"
    assert cards["1234-5678-9012-3456"]["blocked"] is False


def test_unblock_card_not_found():
    # Edge/Invalid case: card_id is not in the dictionary
    cards = {
        "1234-5678-9012-3456": {"blocked": True, "balance": 100}
    }
    success, message = unblock_card(cards, "9999-9999-9999-9999")
    
    assert success is False
    assert message == "Card not found"


def test_unblock_card_not_blocked():
    # Edge case: card exists but is already unblocked (blocked = False)
    cards = {
        "1234-5678-9012-3456": {"blocked": False, "balance": 100}
    }
    success, message = unblock_card(cards, "1234-5678-9012-3456")
    
    assert success is False
    assert message == "Card is not blocked"
    assert cards["1234-5678-9012-3456"]["blocked"] is False


def test_unblock_card_empty_dictionary():
    # Edge case: empty cards dictionary
    cards = {}
    success, message = unblock_card(cards, "1234-5678-9012-3456")
    
    assert success is False
    assert message == "Card not found"


def test_unblock_card_none_id():
    # Invalid input case: card_id is None
    cards = {
        "1234-5678-9012-3456": {"blocked": True, "balance": 100}
    }
    success, message = unblock_card(cards, None)
    
    assert success is False
    assert message == "Card not found"
