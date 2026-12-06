import pytest
from mobile_banking import cash_out


@pytest.fixture(autouse=True)
def mock_fee(monkeypatch):
    """Mock the calculate_cash_out_fee function used by cash_out.
    
    Assuming a simple fee structure (e.g., a flat fee of 5 or 1% of the amount)
    for testing predictability. Let's make it return a fixed fee of 5.0
    or scale with amount. Let's define a simple deterministic fee: 
    fee = 1.0 for any amount > 0.
    """
    monkeypatch.setattr("mobile_banking.calculate_cash_out_fee", lambda amount: 2.0)


def test_wallet_not_found():
    wallets = {"w1": {"balance": 100.0}}
    success, message = cash_out(wallets, "nonexistent", 50.0)
    assert success is False
    assert message == "Wallet not found"


@pytest.mark.parametrize("invalid_amount", [0, -10.0])
def test_invalid_amount(invalid_amount):
    wallets = {"w1": {"balance": 100.0}}
    success, message = cash_out(wallets, "w1", invalid_amount)
    assert success is False
    assert message == "Invalid amount"


def test_insufficient_balance():
    # amount = 50.0, fee = 2.0, total required = 52.0. Balance is 50.0.
    wallets = {"w1": {"balance": 50.0}}
    success, message = cash_out(wallets, "w1", 50.0)
    assert success is False
    assert message == "Insufficient balance"
    # Ensure balance remains unchanged on failure
    assert wallets["w1"]["balance"] == 50.0


def test_successful_cash_out():
    # amount = 50.0, fee = 2.0, total required = 52.0. Balance is 100.0.
    wallets = {"w1": {"balance": 100.0}}
    success, message = cash_out(wallets, "w1", 50.0)
    assert success is True
    assert message == "Cash out of 50.0 successful. Fee: 2.0"
    # 100.0 - 52.0 = 48.0
    assert wallets["w1"]["balance"] == 48.0


def test_exact_balance_cash_out():
    # amount = 48.0, fee = 2.0, total required = 50.0. Balance is exactly 50.0.
    wallets = {"w1": {"balance": 50.0}}
    success, message = cash_out(wallets, "w1", 48.0)
    assert success is True
    assert message == "Cash out of 48.0 successful. Fee: 2.0"
    assert wallets["w1"]["balance"] == 0.0
