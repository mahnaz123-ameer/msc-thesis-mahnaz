import pytest
from cards import make_credit_card_payment

def test_card_not_found():
    cards = {}
    success, message = make_credit_card_payment(cards, "card_999", 100.0)
    assert success is False
    assert message == "Card not found"

def test_not_a_credit_card():
    cards = {
        "card_123": {
            "type": "debit",
            "outstanding": 500.0
        }
    }
    success, message = make_credit_card_payment(cards, "card_123", 100.0)
    assert success is False
    assert message == "Not a credit card"

@pytest.mark.parametrize("invalid_amount", [0, -50.0])
def test_invalid_amount(invalid_amount):
    cards = {
        "card_123": {
            "type": "credit",
            "outstanding": 500.0
        }
    }
    success, message = make_credit_card_payment(cards, "card_123", invalid_amount)
    assert success is False
    assert message == "Invalid amount"

def test_normal_payment_partial():
    cards = {
        "card_123": {
            "type": "credit",
            "outstanding": 500.0
        }
    }
    success, message = make_credit_card_payment(cards, "card_123", 200.0)
    assert success is True
    assert message == "Payment processed"
    assert cards["card_123"]["outstanding"] == 300.0

def test_normal_payment_exact_balance():
    cards = {
        "card_123": {
            "type": "credit",
            "outstanding": 500.0
        }
    }
    success, message = make_credit_card_payment(cards, "card_123", 500.0)
    assert success is True
    assert message == "Payment processed"
    assert cards["card_123"]["outstanding"] == 0

def test_overpayment_reduces_to_zero_not_negative():
    cards = {
        "card_123": {
            "type": "credit",
            "outstanding": 300.0
        }
    }
    success, message = make_credit_card_payment(cards, "card_123", 500.0)
    assert success is True
    assert message == "Payment processed"
    assert cards["card_123"]["outstanding"] == 0
