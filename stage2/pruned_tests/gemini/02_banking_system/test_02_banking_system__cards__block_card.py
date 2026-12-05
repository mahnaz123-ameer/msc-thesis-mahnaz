import pytest
from cards import block_card


def test_block_card_success_default_reason():
    cards = {
        "1234": {"blocked": False, "balance": 100}
    }
    success, message = block_card(cards, "1234")
    
    assert success is True
    assert message == "Card blocked: Lost/Stolen"
    assert cards["1234"]["blocked"] is True


def test_block_card_success_custom_reason():
    cards = {
        "1234": {"blocked": False, "balance": 100}
    }
    success, message = block_card(cards, "1234", reason="Fraudulent activity")
    
    assert success is True
    assert message == "Card blocked: Fraudulent activity"
    assert cards["1234"]["blocked"] is True


def test_block_card_not_found():
    cards = {
        "1234": {"blocked": False, "balance": 100}
    }
    success, message = block_card(cards, "9999")
    
    assert success is False
    assert message == "Card not found"


def test_block_card_already_blocked():
    cards = {
        "1234": {"blocked": True, "balance": 100}
    }
    success, message = block_card(cards, "1234")
    
    assert success is False
    assert message == "Card already blocked"
    assert cards["1234"]["blocked"] is True


def test_block_card_empty_cards_dict():
    cards = {}
    success, message = block_card(cards, "1234")
    
    assert success is False
    assert message == "Card not found"
