import pytest

from mobile_banking import get_wallet_balance


@pytest.fixture
def wallets():
    return {
        "W1": {"balance": 5000},
        "W2": {"balance": 0},
        "W3": {"balance": 123.45},
        "W4": {"balance": -20},
    }


def test_returns_balance(wallets):
    assert get_wallet_balance(wallets, "W1") == 5000


def test_zero_balance(wallets):
    assert get_wallet_balance(wallets, "W2") == 0


def test_float_balance(wallets):
    assert get_wallet_balance(wallets, "W3") == 123.45


def test_negative_balance(wallets):
    assert get_wallet_balance(wallets, "W4") == -20


def test_unknown_wallet_returns_none(wallets):
    assert get_wallet_balance(wallets, "W999") is None


def test_empty_wallets_returns_none():
    assert get_wallet_balance({}, "W1") is None


def test_wallet_id_case_sensitive(wallets):
    assert get_wallet_balance(wallets, "w1") is None


def test_does_not_modify_wallets(wallets):
    get_wallet_balance(wallets, "W1")
    assert wallets["W1"] == {"balance": 5000}


def test_missing_balance_key_raises_key_error():
    with pytest.raises(KeyError):
        get_wallet_balance({"W1": {}}, "W1")


def test_wallets_none_raises_type_error():
    with pytest.raises(TypeError):
        get_wallet_balance(None, "W1")


def test_unhashable_wallet_id_raises_type_error(wallets):
    with pytest.raises(TypeError):
        get_wallet_balance(wallets, ["W1"])
