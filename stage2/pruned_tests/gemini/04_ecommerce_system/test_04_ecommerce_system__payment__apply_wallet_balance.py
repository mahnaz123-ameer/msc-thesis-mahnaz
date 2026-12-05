import pytest
from payment import apply_wallet_balance


def test_user_not_in_wallets():
    """Test when the user_id does not exist in the wallets dictionary."""
    wallets = {"user1": 50.0}
    used, remaining = apply_wallet_balance(wallets, "user2", 30.0)
    
    assert used == 0
    assert remaining == 30.0
    assert wallets == {"user1": 50.0}


def test_wallet_balance_greater_than_amount():
    """Test when the wallet balance exceeds the requested amount."""
    wallets = {"user1": 100.0}
    used, remaining = apply_wallet_balance(wallets, "user1", 30.0)
    
    assert used == 30.0
    assert remaining == 0.0
    assert wallets["user1"] == 70.0


def test_wallet_balance_less_than_amount():
    """Test when the wallet balance is less than the requested amount."""
    wallets = {"user1": 25.5}
    used, remaining = apply_wallet_balance(wallets, "user1", 40.0)
    
    assert used == 25.5
    assert remaining == 14.5
    assert wallets["user1"] == 0.0


def test_wallet_balance_equal_to_amount():
    """Test when the wallet balance exactly matches the requested amount."""
    wallets = {"user1": 50.0}
    used, remaining = apply_wallet_balance(wallets, "user1", 50.0)
    
    assert used == 50.0
    assert remaining == 0.0
    assert wallets["user1"] == 0.0


def test_floating_point_precision():
    """Test that amounts and remaining balances are correctly rounded to 2 decimal places."""
    wallets = {"user1": 10.333}
    used, remaining = apply_wallet_balance(wallets, "user1", 5.111)
    
    assert used == 5.11
    assert remaining == 0.0
    assert wallets["user1"] == 5.223


def test_zero_amount():
    """Test applying a zero amount with available wallet balance."""
    wallets = {"user1": 50.0}
    used, remaining = apply_wallet_balance(wallets, "user1", 0.0)
    
    assert used == 0.0
    assert remaining == 0.0
    assert wallets["user1"] == 50.0


def test_zero_wallet_balance():
    """Test when the user has a zero balance in their wallet."""
    wallets = {"user1": 0.0}
    used, remaining = apply_wallet_balance(wallets, "user1", 40.0)
    
    assert used == 0.0
    assert remaining == 40.0
    assert wallets["user1"] == 0.0
