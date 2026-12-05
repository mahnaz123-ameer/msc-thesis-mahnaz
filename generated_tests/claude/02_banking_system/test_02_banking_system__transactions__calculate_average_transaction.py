import pytest
from transactions import calculate_average_transaction


def txn(amount, t="deposit"):
    return {"type": t, "amount": amount, "description": ""}


def test_average_simple():
    h = {"A1": [txn(100), txn(200), txn(300)]}
    assert calculate_average_transaction(h, "A1") == 200.0


def test_average_includes_all_types():
    h = {"A1": [txn(100, "deposit"), txn(50, "withdrawal")]}
    assert calculate_average_transaction(h, "A1") == 75.0


def test_single_transaction():
    assert calculate_average_transaction({"A1": [txn(42)]}, "A1") == 42.0


def test_rounded_to_two_decimals():
    h = {"A1": [txn(10), txn(10), txn(11)]}
    assert calculate_average_transaction(h, "A1") == 10.33


def test_float_amounts():
    h = {"A1": [txn(0.1), txn(0.2)]}
    assert calculate_average_transaction(h, "A1") == 0.15


def test_unknown_account_returns_zero():
    assert calculate_average_transaction({"A1": [txn(10)]}, "X") == 0.0


def test_empty_history_list_returns_zero():
    assert calculate_average_transaction({"A1": []}, "A1") == 0.0


def test_empty_history_dict():
    assert calculate_average_transaction({}, "A1") == 0.0


def test_does_not_modify_history():
    h = {"A1": [txn(10)]}
    calculate_average_transaction(h, "A1")
    assert h == {"A1": [txn(10)]}


def test_missing_amount_key_raises():
    with pytest.raises(KeyError):
        calculate_average_transaction({"A1": [{"type": "deposit"}]}, "A1")


def test_none_history_raises():
    with pytest.raises(AttributeError):
        calculate_average_transaction(None, "A1")


def test_string_amount_raises():
    with pytest.raises(TypeError):
        calculate_average_transaction({"A1": [txn("10")]}, "A1")
