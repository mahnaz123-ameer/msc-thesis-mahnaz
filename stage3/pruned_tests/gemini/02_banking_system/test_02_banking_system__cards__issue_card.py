import pytest
from cards import issue_card


def test_issue_debit_card_success():
    cards = {}
    success, message = issue_card(cards, "C101", "A1", card_type="debit")
    
    assert success is True
    assert message == "Card issued"
    assert "C101" in cards
    assert cards["C101"] == {
        "account_id": "A1",
        "type": "debit",
        "credit_limit": 0,
        "outstanding": 0,
        "active": True,
        "blocked": False,
        "reward_points": 0,
    }


def test_issue_credit_card_success():
    cards = {}
    success, message = issue_card(cards, "C102", "A2", card_type="credit", credit_limit=5000)
    
    assert success is True
    assert message == "Card issued"
    assert "C102" in cards
    assert cards["C102"] == {
        "account_id": "A2",
        "type": "credit",
        "credit_limit": 5000,
        "outstanding": 0,
        "active": True,
        "blocked": False,
        "reward_points": 0,
    }


def test_issue_card_default_parameters():
    cards = {}
    # Default card_type is "debit", credit_limit is 0
    success, message = issue_card(cards, "C103", "A3")
    
    assert success is True
    assert message == "Card issued"
    assert cards["C103"]["type"] == "debit"
    assert cards["C103"]["credit_limit"] == 0


def test_issue_card_already_exists():
    cards = {"C101": {"account_id": "A1", "type": "debit"}}
    success, message = issue_card(cards, "C101", "A2", card_type="debit")
    
    assert success is False
    assert message == "Card already exists"
    # Ensure existing card was not overwritten
    assert cards["C101"]["account_id"] == "A1"


def test_issue_card_invalid_card_type():
    cards = {}
    success, message = issue_card(cards, "C104", "A4", card_type="prepaid")
    
    assert success is False
    assert message == "Invalid card type"
    assert "C104" not in cards


def test_issue_credit_card_missing_limit():
    cards = {}
    success, message = issue_card(cards, "C105", "A5", card_type="credit", credit_limit=0)
    
    assert success is False
    assert message == "Credit limit required for credit card"
    assert "C105" not in cards


def test_issue_credit_card_negative_limit():
    cards = {}
    success, message = issue_card(cards, "C106", "A6", card_type="credit", credit_limit=-500)
    
    assert success is False
    assert message == "Credit limit required for credit card"
    assert "C106" not in cards
