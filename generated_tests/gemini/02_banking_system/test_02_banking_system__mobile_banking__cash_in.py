import pytest
from mobile_banking import cash_in

def test_cash_in_success():
    wallets = {"w1": {"balance": 1000}}
    success, message = cash_in(wallets, "w1", 5000)
    assert success is True
    assert wallets["w1"]["balance"] == 6000
    assert "successful" in message

def test_cash_in_max_limit():
    wallets = {"w1": {"balance": 0}}
    success, message = cash_in(wallets, "w1", 30000)
    assert success is True
    assert wallets["w1"]["balance"] == 30000

def test_cash_in_wallet_not_found():
    wallets = {"w1": {"balance": 1000}}
    success, message = cash_in(wallets, "w2", 5000)
    assert success is False
    assert message == "Wallet not found"
    assert wallets["w1"]["balance"] == 1000

def test_cash_in_zero_amount():
    wallets = {"w1": {"balance": 1000}}
    success, message = cash_in(wallets, "w1", 0)
    assert success is False
    assert message == "Invalid amount"
    assert wallets["w1"]["balance"] == 1000

def test_cash_in_negative_amount():
    wallets = {"w1": {"balance": 1000}}
    success, message = cash_in(wallets, "w1", -500)
    assert success is False
    assert message == "Invalid amount"
    assert wallets["w1"]["balance"] == 1000

def test_cash_in_exceeds_limit():
    wallets = {"w1": {"balance": 1000}}
    success, message = cash_in(wallets, "w1", 30001)
    assert success is False
    assert message == "Single cash-in limit is 30,000"
    assert wallets["w1"]["balance"] == 1000
