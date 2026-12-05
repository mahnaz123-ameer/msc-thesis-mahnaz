import pytest
from mobile_banking import pay_bill


def test_pay_bill_success_default_type():
    wallets = {"w1": {"balance": 100.0}}
    success, message = pay_bill(wallets, "w1", "biller_123", 40.0)
    
    assert success is True
    assert wallets["w1"]["balance"] == 60.0
    assert "Electricity bill of 40.0 paid to biller_123" in message


def test_pay_bill_success_custom_type():
    wallets = {"w2": {"balance": 250.0}}
    success, message = pay_bill(wallets, "w2", "biller_456", 100.0, bill_type="water")
    
    assert success is True
    assert wallets["w2"]["balance"] == 150.0
    assert "Water bill of 100.0 paid to biller_456" in message


def test_pay_bill_wallet_not_found():
    wallets = {"w1": {"balance": 100.0}}
    success, message = pay_bill(wallets, "nonexistent_wallet", "biller_123", 50.0)
    
    assert success is False
    assert message == "Wallet not found"
    assert wallets["w1"]["balance"] == 100.0


def test_pay_bill_zero_amount():
    wallets = {"w1": {"balance": 100.0}}
    success, message = pay_bill(wallets, "w1", "biller_123", 0)
    
    assert success is False
    assert message == "Invalid bill amount"
    assert wallets["w1"]["balance"] == 100.0


def test_pay_bill_negative_amount():
    wallets = {"w1": {"balance": 100.0}}
    success, message = pay_bill(wallets, "w1", "biller_123", -20.0)
    
    assert success is False
    assert message == "Invalid bill amount"
    assert wallets["w1"]["balance"] == 100.0


def test_pay_bill_insufficient_balance():
    wallets = {"w1": {"balance": 50.0}}
    success, message = pay_bill(wallets, "w1", "biller_123", 100.0)
    
    assert success is False
    assert message == "Insufficient balance"
    assert wallets["w1"]["balance"] == 50.0


def test_pay_bill_exact_balance():
    wallets = {"w1": {"balance": 75.50}}
    success, message = pay_bill(wallets, "w1", "biller_123", 75.50, bill_type="internet")
    
    assert success is True
    assert wallets["w1"]["balance"] == 0.0
    assert "Internet bill of 75.5 paid to biller_123" in message
