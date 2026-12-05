import pytest
from cards import make_credit_card_payment


@pytest.fixture
def cards():
    return {
        "C1": {"type": "credit", "credit_limit": 5000, "outstanding": 1000},
        "D1": {"type": "debit", "credit_limit": 0, "outstanding": 0},
    }


def test_partial_payment(cards):
    assert make_credit_card_payment(cards, "C1", 400) == (True, "Payment processed")
    assert cards["C1"]["outstanding"] == 600


def test_full_payment(cards):
    assert make_credit_card_payment(cards, "C1", 1000) == (True, "Payment processed")
    assert cards["C1"]["outstanding"] == 0


def test_overpayment_floors_at_zero(cards):
    assert make_credit_card_payment(cards, "C1", 1500) == (True, "Payment processed")
    assert cards["C1"]["outstanding"] == 0


def test_payment_on_zero_outstanding():
    cards = {"C": {"type": "credit", "outstanding": 0}}
    assert make_credit_card_payment(cards, "C", 100) == (True, "Payment processed")
    assert cards["C"]["outstanding"] == 0


def test_float_payment(cards):
    make_credit_card_payment(cards, "C1", 0.5)
    assert cards["C1"]["outstanding"] == pytest.approx(999.5)


def test_zero_payment_rejected(cards):
    assert make_credit_card_payment(cards, "C1", 0) == (False, "Invalid amount")
    assert cards["C1"]["outstanding"] == 1000


def test_negative_payment_rejected(cards):
    assert make_credit_card_payment(cards, "C1", -100) == (False, "Invalid amount")
    assert cards["C1"]["outstanding"] == 1000


def test_debit_card_rejected(cards):
    assert make_credit_card_payment(cards, "D1", 100) == (False, "Not a credit card")


def test_unknown_card(cards):
    assert make_credit_card_payment(cards, "X", 100) == (False, "Card not found")


def test_type_checked_before_amount(cards):
    assert make_credit_card_payment(cards, "D1", -5) == (False, "Not a credit card")


def test_none_amount_raises(cards):
    with pytest.raises(TypeError):
        make_credit_card_payment(cards, "C1", None)
