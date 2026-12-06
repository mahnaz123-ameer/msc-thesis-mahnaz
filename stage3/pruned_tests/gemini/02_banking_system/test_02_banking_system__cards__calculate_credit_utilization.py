import pytest
from cards import calculate_credit_utilization


def test_calculate_credit_utilization_rounding():
    cards = {
        "c1": {
            "type": "credit",
            "credit_limit": 300.0,
            "outstanding": 100.0
        }
    }
    # 100 / 300 * 100 = 33.333333333333336 -> rounds to 33.33
    assert calculate_credit_utilization(cards, "c1") == 33.33




def test_calculate_credit_utilization_card_not_found():
    cards = {
        "c1": {
            "type": "credit",
            "credit_limit": 1000.0,
            "outstanding": 250.0
        }
    }
    assert calculate_credit_utilization(cards, "nonexistent") is None


def test_calculate_credit_utilization_zero_credit_limit():
    cards = {
        "c1": {
            "type": "credit",
            "credit_limit": 0.0,
            "outstanding": 100.0
        }
    }
    assert calculate_credit_utilization(cards, "c1") is None
