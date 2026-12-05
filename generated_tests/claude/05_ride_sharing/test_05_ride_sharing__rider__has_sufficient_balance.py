import pytest
from rider import has_sufficient_balance


@pytest.fixture
def riders():
    return {
        "U1": {"name": "Alice", "wallet_balance": 200},
        "U2": {"name": "Bob", "wallet_balance": 0},
    }


def test_balance_greater_than_amount(riders):
    assert has_sufficient_balance(riders, "U1", 150) is True


def test_balance_equal_to_amount(riders):
    assert has_sufficient_balance(riders, "U1", 200) is True


def test_balance_less_than_amount(riders):
    assert has_sufficient_balance(riders, "U1", 200.01) is False


def test_zero_balance_zero_amount(riders):
    assert has_sufficient_balance(riders, "U2", 0) is True


def test_zero_balance_positive_amount(riders):
    assert has_sufficient_balance(riders, "U2", 1) is False


def test_negative_amount_always_sufficient(riders):
    assert has_sufficient_balance(riders, "U2", -10) is True


def test_float_balance_and_amount():
    riders = {"U1": {"wallet_balance": 99.99}}
    assert has_sufficient_balance(riders, "U1", 99.99) is True
    assert has_sufficient_balance(riders, "U1", 100) is False


def test_unknown_rider_returns_false(riders):
    assert has_sufficient_balance(riders, "X", 0) is False


def test_empty_riders_returns_false():
    assert has_sufficient_balance({}, "U1", 10) is False


def test_does_not_modify_balance(riders):
    has_sufficient_balance(riders, "U1", 50)
    assert riders["U1"]["wallet_balance"] == 200


def test_none_amount_raises_type_error(riders):
    with pytest.raises(TypeError):
        has_sufficient_balance(riders, "U1", None)


def test_string_amount_raises_type_error(riders):
    with pytest.raises(TypeError):
        has_sufficient_balance(riders, "U1", "100")


def test_missing_wallet_key_raises_key_error():
    with pytest.raises(KeyError):
        has_sufficient_balance({"U1": {}}, "U1", 10)
