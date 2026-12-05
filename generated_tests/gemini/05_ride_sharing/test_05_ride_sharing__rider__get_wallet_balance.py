from rider import get_wallet_balance


def test_get_wallet_balance_normal():
    riders = {
        1: {"wallet_balance": 50.0},
        2: {"wallet_balance": 12.5},
    }
    assert get_wallet_balance(riders, 1) == 50.0
    assert get_wallet_balance(riders, 2) == 12.5


def test_get_wallet_balance_zero_and_negative():
    riders = {
        1: {"wallet_balance": 0.0},
        2: {"wallet_balance": -5.0},
    }
    assert get_wallet_balance(riders, 1) == 0.0
    assert get_wallet_balance(riders, 2) == -5.0


def test_get_wallet_balance_rider_not_found():
    riders = {
        1: {"wallet_balance": 100.0}
    }
    assert get_wallet_balance(riders, 999) is None


def test_get_wallet_balance_empty_riders_dict():
    riders = {}
    assert get_wallet_balance(riders, 1) is None


def test_get_wallet_balance_different_key_types():
    riders = {
        "rider_abc": {"wallet_balance": 75.0},
        10: {"wallet_balance": 25.0},
    }
    assert get_wallet_balance(riders, "rider_abc") == 75.0
    assert get_wallet_balance(riders, 10) == 25.0
    assert get_wallet_balance(riders, "rider_xyz") is None
