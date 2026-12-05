import pytest
from cards import issue_card


def test_issue_default_debit_card():
    cards = {}
    assert issue_card(cards, "C1", "A1") == (True, "Card issued")
    assert cards["C1"] == {
        "account_id": "A1",
        "type": "debit",
        "credit_limit": 0,
        "outstanding": 0,
        "active": True,
        "blocked": False,
        "reward_points": 0,
    }


def test_issue_credit_card():
    cards = {}
    assert issue_card(cards, "C2", "A1", "credit", 5000) == (True, "Card issued")
    assert cards["C2"]["type"] == "credit"
    assert cards["C2"]["credit_limit"] == 5000


def test_issue_credit_card_minimal_positive_limit():
    cards = {}
    assert issue_card(cards, "C", "A", "credit", 0.01) == (True, "Card issued")


def test_debit_card_with_limit_stores_limit():
    cards = {}
    issue_card(cards, "C", "A", "debit", 1000)
    assert cards["C"]["credit_limit"] == 1000


def test_multiple_cards_same_account():
    cards = {}
    issue_card(cards, "C1", "A1")
    issue_card(cards, "C2", "A1", "credit", 100)
    assert set(cards) == {"C1", "C2"}


def test_duplicate_card_rejected():
    cards = {"C1": {"type": "debit"}}
    assert issue_card(cards, "C1", "A1") == (False, "Card already exists")
    assert cards["C1"] == {"type": "debit"}


def test_invalid_card_type():
    cards = {}
    assert issue_card(cards, "C1", "A1", "prepaid") == (False, "Invalid card type")
    assert cards == {}


def test_card_type_case_sensitive():
    assert issue_card({}, "C1", "A1", "Credit", 100) == (False, "Invalid card type")


def test_credit_card_zero_limit_rejected():
    cards = {}
    assert issue_card(cards, "C1", "A1", "credit") == (False, "Credit limit required for credit card")
    assert cards == {}


def test_credit_card_negative_limit_rejected():
    assert issue_card({}, "C1", "A1", "credit", -100) == (False, "Credit limit required for credit card")


def test_credit_none_limit_raises():
    with pytest.raises(TypeError):
        issue_card({}, "C1", "A1", "credit", None)


def test_none_cards_raises():
    with pytest.raises(TypeError):
        issue_card(None, "C1", "A1")
