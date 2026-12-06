import pytest
from cards import upgrade_credit_limit

def test_upgrade_credit_limit_success():
    cards = {
        "c1": {"type": "credit", "credit_limit": 1000}
    }
    success, message = upgrade_credit_limit(cards, "c1", 1500)
    assert success is True
    assert message == "Credit limit upgraded"
    assert cards["c1"]["credit_limit"] == 1500

def test_upgrade_credit_limit_card_not_found():
    cards = {
        "c1": {"type": "credit", "credit_limit": 1000}
    }
    success, message = upgrade_credit_limit(cards, "c999", 1500)
    assert success is False
    assert message == "Card not found"

def test_upgrade_credit_limit_not_a_credit_card():
    cards = {
        "d1": {"type": "debit", "credit_limit": 0}
    }
    success, message = upgrade_credit_limit(cards, "d1", 1500)
    assert success is False
    assert message == "Not a credit card"

def test_upgrade_credit_limit_equal_to_current():
    cards = {
        "c1": {"type": "credit", "credit_limit": 1000}
    }
    success, message = upgrade_credit_limit(cards, "c1", 1000)
    assert success is False
    assert message == "New limit must be higher than current limit"
    assert cards["c1"]["credit_limit"] == 1000

def test_upgrade_credit_limit_lower_than_current():
    cards = {
        "c1": {"type": "credit", "credit_limit": 1000}
    }
    success, message = upgrade_credit_limit(cards, "c1", 500)
    assert success is False
    assert message == "New limit must be higher than current limit"
    assert cards["c1"]["credit_limit"] == 1000
