import pytest
from mobile_banking import transfer_to_bank

def test_transfer_success():
    wallets = {
        "w1": {"balance": 200.0}
    }
    # amount = 100, fee = 100 * 0.015 = 1.5, total = 101.5
    success, message = transfer_to_bank(wallets, "w1", "bank123", 100)
    assert success is True
    assert "Transferred 100 to bank. Fee: 1.5" in message
    assert wallets["w1"]["balance"] == 98.5

def test_wallet_not_found():
    wallets = {
        "w1": {"balance": 200.0}
    }
    success, message = transfer_to_bank(wallets, "nonexistent", "bank123", 100)
    assert success is False
    assert message == "Wallet not found"

def test_amount_below_minimum():
    wallets = {
        "w1": {"balance": 200.0}
    }
    success, message = transfer_to_bank(wallets, "w1", "bank123", 49.99)
    assert success is False
    assert message == "Minimum transfer is 50"

def test_amount_exact_minimum():
    wallets = {
        "w1": {"balance": 200.0}
    }
    # amount = 50, fee = 50 * 0.015 = 0.75, total = 50.75
    success, message = transfer_to_bank(wallets, "w1", "bank123", 50)
    assert success is True
    assert "Transferred 50 to bank. Fee: 0.75" in message
    assert wallets["w1"]["balance"] == 200.0 - 50.75

def test_insufficient_balance():
    wallets = {
        "w1": {"balance": 60.0}
    }
    # amount = 60, fee = 0.9, total = 60.9 > 60.0
    success, message = transfer_to_bank(wallets, "w1", "bank123", 60)
    assert success is False
    assert message == "Insufficient balance"
    # Balance should remain unchanged on failure
    assert wallets["w1"]["balance"] == 60.0

def test_exact_balance_with_fee():
    wallets = {
        "w1": {"balance": 101.5}
    }
    # amount = 100, fee = 1.5, total = 101.5 (exact match)
    success, message = transfer_to_bank(wallets, "w1", "bank123", 100)
    assert success is True
    assert wallets["w1"]["balance"] == 0.0
