import pytest
from mobile_banking import get_wallet_balance


def test_get_wallet_balance_normal():
    wallets = {
        "w1": {"balance": 100.50},
        "w2": {"balance": 0.0},
        "w3": {"balance": -50.25}
    }
    assert get_wallet_balance(wallets, "w1") == 100.50
    assert get_wallet_balance(wallets, "w2") == 0.0
    assert get_wallet_balance(wallets, "w3") == -50.25


def test_get_wallet_balance_wallet_not_found():
    wallets = {
        "w1": {"balance": 100.50}
    }
    assert get_wallet_balance(wallets, "nonexistent") is None
    assert get_wallet_balance(wallets, "") is None


def test_get_wallet_balance_empty_wallets():
    wallets = {}
    assert get_wallet_balance(wallets, "w1") is None


def test_get_wallet_balance_invalid_inputs():
    # Passing invalid types for wallets or wallet_id should be handled or raise appropriately
    with pytest.raises(TypeError):
        get_wallet_balance(None, "w1")

    with pytest.raises(TypeError):
        get_wallet_balance(["w1"], "w1")

    # Unhashable wallet_id type should raise TypeError (as dict keys must be hashable)
    wallets = {"w1": {"balance": 100}}
    with pytest.raises(TypeError):
        get_wallet_balance(wallets, ["w1"])
