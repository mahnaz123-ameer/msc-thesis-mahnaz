import pytest
from cards import upgrade_credit_limit


@pytest.fixture
def cards():
    return {
        "C1": {"type": "credit", "credit_limit": 5000, "outstanding": 1000},
        "D1": {"type": "debit", "credit_limit": 0, "outstanding": 0},
    }


def test_upgrade_success(cards):
    assert upgrade_credit_limit(cards, "C1", 10000) == (True, "Credit limit upgraded")
    assert cards["C1"]["credit_limit"] == 10000


def test_upgrade_by_small_amount(cards):
    assert upgrade_credit_limit(cards, "C1", 5000.01) == (True, "Credit limit upgraded")
    assert cards["C1"]["credit_limit"] == 5000.01


def test_upgrade_keeps_outstanding(cards):
    upgrade_credit_limit(cards, "C1", 8000)
    assert cards["C1"]["outstanding"] == 1000


def test_same_limit_rejected(cards):
    assert upgrade_credit_limit(cards, "C1", 5000) == (False, "New limit must be higher than current limit")
    assert cards["C1"]["credit_limit"] == 5000


def test_lower_limit_rejected(cards):
    assert upgrade_credit_limit(cards, "C1", 1000) == (False, "New limit must be higher than current limit")


def test_negative_limit_rejected(cards):
    assert upgrade_credit_limit(cards, "C1", -1) == (False, "New limit must be higher than current limit")


def test_successive_upgrades(cards):
    upgrade_credit_limit(cards, "C1", 6000)
    assert upgrade_credit_limit(cards, "C1", 5500)[0] is False
    assert upgrade_credit_limit(cards, "C1", 7000)[0] is True
    assert cards["C1"]["credit_limit"] == 7000


def test_debit_card_rejected(cards):
    assert upgrade_credit_limit(cards, "D1", 1000) == (False, "Not a credit card")
    assert cards["D1"]["credit_limit"] == 0


def test_unknown_card(cards):
    assert upgrade_credit_limit(cards, "X", 1000) == (False, "Card not found")


def test_none_limit_raises(cards):
    with pytest.raises(TypeError):
        upgrade_credit_limit(cards, "C1", None)


def test_string_limit_raises(cards):
    with pytest.raises(TypeError):
        upgrade_credit_limit(cards, "C1", "10000")
