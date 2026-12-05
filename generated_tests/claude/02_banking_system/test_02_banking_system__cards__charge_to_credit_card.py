import pytest
from cards import charge_to_credit_card


def make_cards():
    return {
        "C1": {"account_id": "A1", "type": "credit", "credit_limit": 1000, "outstanding": 200,
               "active": True, "blocked": False, "reward_points": 0},
        "D1": {"account_id": "A1", "type": "debit", "credit_limit": 0, "outstanding": 0,
               "active": True, "blocked": False, "reward_points": 0},
        "B1": {"account_id": "A2", "type": "credit", "credit_limit": 1000, "outstanding": 0,
               "active": True, "blocked": True, "reward_points": 0},
    }


def test_charge_success():
    cards = make_cards()
    assert charge_to_credit_card(cards, "C1", 300) == (True, "Charge applied")
    assert cards["C1"]["outstanding"] == 500


def test_charge_exactly_available_credit():
    cards = make_cards()
    assert charge_to_credit_card(cards, "C1", 800) == (True, "Charge applied")
    assert cards["C1"]["outstanding"] == 1000


def test_charge_exceeding_available_credit():
    cards = make_cards()
    assert charge_to_credit_card(cards, "C1", 800.01) == (False, "Insufficient credit limit")
    assert cards["C1"]["outstanding"] == 200


def test_consecutive_charges_reduce_available_credit():
    cards = make_cards()
    charge_to_credit_card(cards, "C1", 500)
    assert charge_to_credit_card(cards, "C1", 400) == (False, "Insufficient credit limit")


def test_zero_charge_is_applied():
    cards = make_cards()
    assert charge_to_credit_card(cards, "C1", 0) == (True, "Charge applied")
    assert cards["C1"]["outstanding"] == 200


def test_unknown_card():
    assert charge_to_credit_card(make_cards(), "X", 100) == (False, "Card not found")


def test_debit_card_rejected():
    cards = make_cards()
    assert charge_to_credit_card(cards, "D1", 10) == (False, "Not a credit card")
    assert cards["D1"]["outstanding"] == 0


def test_blocked_card_rejected():
    cards = make_cards()
    ok, msg = charge_to_credit_card(cards, "B1", 10)
    assert ok is False
    assert cards["B1"]["outstanding"] == 0


def test_invalid_card_message_comes_from_validation(monkeypatch):
    monkeypatch.setitem(charge_to_credit_card.__globals__, "validate_card",
                        lambda cards, card_id: (False, "Card expired"))
    cards = make_cards()
    assert charge_to_credit_card(cards, "C1", 10) == (False, "Card expired")
    assert cards["C1"]["outstanding"] == 200


def test_none_amount_raises():
    with pytest.raises(TypeError):
        charge_to_credit_card(make_cards(), "C1", None)
