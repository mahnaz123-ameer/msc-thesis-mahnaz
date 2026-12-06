import pytest
from cards import calculate_credit_utilization


def make_card(outstanding, limit, card_type="credit"):
    return {"type": card_type, "credit_limit": limit, "outstanding": outstanding}










def test_rounding_to_two_decimals():
    assert calculate_credit_utilization({"C": make_card(1, 3)}, "C") == 33.33


def test_debit_card_returns_none():
    assert calculate_credit_utilization({"C": make_card(100, 1000, "debit")}, "C") is None


def test_zero_limit_returns_none():
    assert calculate_credit_utilization({"C": make_card(100, 0)}, "C") is None


def test_unknown_card_returns_none():
    assert calculate_credit_utilization({}, "C") is None


def test_negative_limit_gives_negative_utilization():
    assert calculate_credit_utilization({"C": make_card(100, -1000)}, "C") == -10.0


def test_missing_type_key_raises():
    with pytest.raises(KeyError):
        calculate_credit_utilization({"C": {"credit_limit": 100, "outstanding": 1}}, "C")


def test_missing_outstanding_raises():
    with pytest.raises(KeyError):
        calculate_credit_utilization({"C": {"type": "credit", "credit_limit": 100}}, "C")


def test_none_cards_raises():
    with pytest.raises(TypeError):
        calculate_credit_utilization(None, "C")
