import pytest
from rider import get_wallet_balance


@pytest.fixture
def riders():
    return {
        "U1": {"name": "Alice", "wallet_balance": 250.5},
        "U2": {"name": "Bob", "wallet_balance": 0},
        "U3": {"name": "Carol", "wallet_balance": -20},
    }


def test_get_balance_existing_rider(riders):
    assert get_wallet_balance(riders, "U1") == 250.5


def test_get_balance_zero(riders):
    assert get_wallet_balance(riders, "U2") == 0


def test_get_balance_negative_returned_as_is(riders):
    assert get_wallet_balance(riders, "U3") == -20


def test_get_balance_does_not_modify(riders):
    snapshot = {k: dict(v) for k, v in riders.items()}
    get_wallet_balance(riders, "U1")
    assert riders == snapshot


def test_get_balance_large_value():
    assert get_wallet_balance({"U1": {"wallet_balance": 10**9}}, "U1") == 10**9


def test_get_balance_unknown_rider_returns_none(riders):
    assert get_wallet_balance(riders, "X") is None


def test_get_balance_empty_riders_returns_none():
    assert get_wallet_balance({}, "U1") is None


def test_get_balance_none_id_returns_none(riders):
    assert get_wallet_balance(riders, None) is None


def test_get_balance_missing_key_raises_key_error():
    with pytest.raises(KeyError):
        get_wallet_balance({"U1": {"name": "Alice"}}, "U1")


def test_get_balance_none_riders_raises_type_error():
    with pytest.raises(TypeError):
        get_wallet_balance(None, "U1")


def test_get_balance_unhashable_id_raises_type_error(riders):
    with pytest.raises(TypeError):
        get_wallet_balance(riders, ["U1"])
