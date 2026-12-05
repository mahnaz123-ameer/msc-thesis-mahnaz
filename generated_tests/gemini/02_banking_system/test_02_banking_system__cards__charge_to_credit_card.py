import pytest
from cards import charge_to_credit_card


# Mock helper functions assuming they exist in the same module or environment.
# Since we only import charge_to_credit_card, we can patch/mock validate_card 
# and get_available_credit if needed, or rely on them working alongside cards dict structure.
# Standard structure of a card in this context:
# cards = {
#     "card_1": {
#         "type": "credit",
#         "outstanding": 50.0,
#         "limit": 500.0,  # or however get_available_credit calculates it
#         "status": "active"
#     }
# }

@pytest.fixture
def sample_cards():
    return {
        "cc_1": {
            "type": "credit",
            "outstanding": 100.0,
            "limit": 500.0,
            "status": "active"
        },
        "dc_1": {
            "type": "debit",
            "outstanding": 0.0,
            "balance": 500.0,
            "status": "active"
        }
    }


def test_charge_card_not_found(sample_cards):
    success, msg = charge_to_credit_card(sample_cards, "non_existent", 50.0)
    assert success is False
    assert msg == "Card not found"


def test_charge_not_a_credit_card(sample_cards, monkeypatch):
    # Mock validation to return True so we can test the card type check
    monkeypatch.setattr("cards.validate_card", lambda cards, cid: (True, "Valid"))
    
    success, msg = charge_to_credit_card(sample_cards, "dc_1", 50.0)
    assert success is False
    assert msg == "Not a credit card"


def test_charge_validation_failure(sample_cards, monkeypatch):
    monkeypatch.setattr("cards.validate_card", lambda cards, cid: (False, "Card is blocked"))
    
    success, msg = charge_to_credit_card(sample_cards, "cc_1", 50.0)
    assert success is False
    assert msg == "Card is blocked"


def test_charge_insufficient_credit(sample_cards, monkeypatch):
    monkeypatch.setattr("cards.validate_card", lambda cards, cid: (True, "Valid"))
    monkeypatch.setattr("cards.get_available_credit", lambda cards, cid: 200.0)
    
    # Attempting to charge 250 when available credit is 200
    success, msg = charge_to_credit_card(sample_cards, "cc_1", 250.0)
    assert success is False
    assert msg == "Insufficient credit limit"
    # Ensure outstanding balance was not modified
    assert sample_cards["cc_1"]["outstanding"] == 100.0


def test_charge_successful(sample_cards, monkeypatch):
    monkeypatch.setattr("cards.validate_card", lambda cards, cid: (True, "Valid"))
    monkeypatch.setattr("cards.get_available_credit", lambda cards, cid: 400.0)
    
    success, msg = charge_to_credit_card(sample_cards, "cc_1", 150.0)
    assert success is True
    assert msg == "Charge applied"
    # Ensure outstanding balance increased correctly
    assert sample_cards["cc_1"]["outstanding"] == 250.0


def test_charge_exact_available_credit(sample_cards, monkeypatch):
    monkeypatch.setattr("cards.validate_card", lambda cards, cid: (True, "Valid"))
    monkeypatch.setattr("cards.get_available_credit", lambda cards, cid: 400.0)
    
    # Charge exactly the available amount
    success, msg = charge_to_credit_card(sample_cards, "cc_1", 400.0)
    assert success is True
    assert msg == "Charge applied"
    assert sample_cards["cc_1"]["outstanding"] == 500.0


def test_charge_zero_amount(sample_cards, monkeypatch):
    monkeypatch.setattr("cards.validate_card", lambda cards, cid: (True, "Valid"))
    monkeypatch.setattr("cards.get_available_credit", lambda cards, cid: 400.0)
    
    success, msg = charge_to_credit_card(sample_cards, "cc_1", 0.0)
    assert success is True
    assert msg == "Charge applied"
    assert sample_cards["cc_1"]["outstanding"] == 100.0
