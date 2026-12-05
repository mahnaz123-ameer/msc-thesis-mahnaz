import pytest

from fraud import check_transaction_velocity


def test_below_max_count_not_flagged():
    txns = {"A": [1, 2, 3, 4]}
    assert check_transaction_velocity(txns, "A") is False


def test_exactly_max_count_flagged():
    txns = {"A": [1, 2, 3, 4, 5]}
    assert check_transaction_velocity(txns, "A") is True


def test_above_max_count_flagged():
    txns = {"A": list(range(20))}
    assert check_transaction_velocity(txns, "A") is True


def test_no_transactions_not_flagged():
    assert check_transaction_velocity({"A": []}, "A") is False


def test_unknown_account_not_flagged():
    assert check_transaction_velocity({"A": [1, 2, 3, 4, 5]}, "B") is False


def test_empty_transactions_dict():
    assert check_transaction_velocity({}, "A") is False


def test_custom_max_count_flagged():
    assert check_transaction_velocity({"A": [1, 2]}, "A", max_count=2) is True


def test_custom_max_count_not_flagged():
    assert check_transaction_velocity({"A": [1, 2]}, "A", max_count=3) is False


def test_max_count_one_with_one_transaction():
    assert check_transaction_velocity({"A": [1]}, "A", max_count=1) is True


def test_time_window_does_not_affect_result():
    txns = {"A": [1, 2, 3, 4, 5]}
    assert check_transaction_velocity(txns, "A", time_window_minutes=1) is True
    assert check_transaction_velocity(txns, "A", time_window_minutes=10000) is True


def test_does_not_modify_transactions():
    txns = {"A": [1, 2, 3, 4, 5, 6]}
    check_transaction_velocity(txns, "A")
    assert txns == {"A": [1, 2, 3, 4, 5, 6]}


def test_transactions_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        check_transaction_velocity(None, "A")


def test_non_integer_max_count_raises_type_error():
    with pytest.raises(TypeError):
        check_transaction_velocity({"A": [1, 2, 3]}, "A", max_count="5")
