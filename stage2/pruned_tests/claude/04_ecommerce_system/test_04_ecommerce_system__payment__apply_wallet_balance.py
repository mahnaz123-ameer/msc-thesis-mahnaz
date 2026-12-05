import pytest
from payment import apply_wallet_balance


def test_wallet_covers_full_amount():
    wallets = {"u1": 500}
    assert apply_wallet_balance(wallets, "u1", 200) == (200, 0)
    assert wallets["u1"] == 300


def test_wallet_partially_covers_amount():
    wallets = {"u1": 100}
    assert apply_wallet_balance(wallets, "u1", 250) == (100, 150)
    assert wallets["u1"] == 0


def test_wallet_exact_amount():
    wallets = {"u1": 100}
    assert apply_wallet_balance(wallets, "u1", 100) == (100, 0)
    assert wallets["u1"] == 0


def test_wallet_zero_balance():
    wallets = {"u1": 0}
    assert apply_wallet_balance(wallets, "u1", 50) == (0, 50)
    assert wallets["u1"] == 0


def test_zero_amount():
    wallets = {"u1": 100}
    assert apply_wallet_balance(wallets, "u1", 0) == (0, 0)
    assert wallets["u1"] == 100


def test_unknown_user_pays_full_amount():
    wallets = {"u1": 100}
    assert apply_wallet_balance(wallets, "u2", 80) == (0, 80)
    assert wallets == {"u1": 100}


def test_empty_wallets():
    assert apply_wallet_balance({}, "u1", 10) == (0, 10)


def test_float_amounts_rounded():
    wallets = {"u1": 10.5}
    used, remaining = apply_wallet_balance(wallets, "u1", 20.25)
    assert used == 10.5
    assert remaining == 9.75


def test_repeated_use_depletes_wallet():
    wallets = {"u1": 100}
    apply_wallet_balance(wallets, "u1", 60)
    assert apply_wallet_balance(wallets, "u1", 60) == (40, 20)
    assert wallets["u1"] == 0


def test_none_amount_raises():
    with pytest.raises(TypeError):
        apply_wallet_balance({"u1": 100}, "u1", None)


def test_string_amount_raises():
    with pytest.raises(TypeError):
        apply_wallet_balance({"u1": 100}, "u1", "50")


def test_none_wallets_raises():
    with pytest.raises(TypeError):
        apply_wallet_balance(None, "u1", 50)
