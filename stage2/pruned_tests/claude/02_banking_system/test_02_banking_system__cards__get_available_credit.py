import pytest
from cards import get_available_credit


def card(limit, outstanding, card_type="credit"):
    return {"type": card_type, "credit_limit": limit, "outstanding": outstanding}


def test_available_credit_normal():
    assert get_available_credit({"C": card(5000, 1200)}, "C") == 3800


def test_no_outstanding():
    assert get_available_credit({"C": card(5000, 0)}, "C") == 5000


def test_fully_used():
    assert get_available_credit({"C": card(5000, 5000)}, "C") == 0


def test_over_limit_returns_negative():
    assert get_available_credit({"C": card(5000, 5500)}, "C") == -500


def test_float_values():
    assert get_available_credit({"C": card(1000.5, 0.25)}, "C") == pytest.approx(1000.25)


def test_zero_limit_credit_card():
    assert get_available_credit({"C": card(0, 0)}, "C") == 0


def test_debit_card_returns_none():
    assert get_available_credit({"C": card(0, 0, "debit")}, "C") is None


def test_unknown_card_returns_none():
    assert get_available_credit({"C": card(100, 0)}, "X") is None


def test_empty_cards_returns_none():
    assert get_available_credit({}, "C") is None


def test_type_case_sensitive():
    assert get_available_credit({"C": card(100, 0, "Credit")}, "C") is None


def test_missing_limit_key_raises():
    with pytest.raises(KeyError):
        get_available_credit({"C": {"type": "credit", "outstanding": 0}}, "C")


def test_none_cards_raises():
    with pytest.raises(TypeError):
        get_available_credit(None, "C")
