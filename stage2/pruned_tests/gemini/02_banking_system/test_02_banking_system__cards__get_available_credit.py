import pytest
from cards import get_available_credit


def test_get_available_credit_normal():
    cards = {
        "c1": {
            "type": "credit",
            "credit_limit": 1000.0,
            "outstanding": 250.0
        }
    }
    assert get_available_credit(cards, "c1") == 750.0


def test_get_available_credit_zero_outstanding():
    cards = {
        "c1": {
            "type": "credit",
            "credit_limit": 500.0,
            "outstanding": 0.0
        }
    }
    assert get_available_credit(cards, "c1") == 500.0


def test_get_available_credit_fully_utilized():
    cards = {
        "c1": {
            "type": "credit",
            "credit_limit": 1000.0,
            "outstanding": 1000.0
        }
    }
    assert get_available_credit(cards, "c1") == 0.0


def test_get_available_credit_over_limit():
    cards = {
        "c1": {
            "type": "credit",
            "credit_limit": 1000.0,
            "outstanding": 1200.0
        }
    }
    assert get_available_credit(cards, "c1") == -200.0


def test_get_available_credit_card_not_found():
    cards = {
        "c1": {
            "type": "credit",
            "credit_limit": 1000.0,
            "outstanding": 250.0
        }
    }
    assert get_available_credit(cards, "nonexistent") is None


def test_get_available_credit_not_credit_card():
    cards = {
        "d1": {
            "type": "debit",
            "credit_limit": 1000.0,
            "outstanding": 0.0
        }
    }
    assert get_available_credit(cards, "d1") is None


def test_get_available_credit_empty_cards():
    cards = {}
    assert get_available_credit(cards, "c1") is None
