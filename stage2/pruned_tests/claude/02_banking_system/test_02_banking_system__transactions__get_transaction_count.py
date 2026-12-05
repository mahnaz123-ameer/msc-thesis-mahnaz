import pytest

from transactions import get_transaction_count


@pytest.fixture
def history():
    return {
        "A": [{"amount": 1}, {"amount": 2}, {"amount": 3}],
        "B": [],
        "C": [{"amount": 10}],
    }


def test_multiple_transactions(history):
    assert get_transaction_count(history, "A") == 3


def test_single_transaction(history):
    assert get_transaction_count(history, "C") == 1


def test_empty_list_returns_zero(history):
    assert get_transaction_count(history, "B") == 0


def test_unknown_account_returns_zero(history):
    assert get_transaction_count(history, "Z") == 0


def test_empty_history_returns_zero():
    assert get_transaction_count({}, "A") == 0


def test_large_history():
    assert get_transaction_count({"A": [None] * 5000}, "A") == 5000


def test_none_account_id(history):
    assert get_transaction_count(history, None) == 0


def test_does_not_modify_history(history):
    get_transaction_count(history, "Z")
    assert "Z" not in history


def test_history_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_transaction_count(None, "A")


def test_value_none_raises_type_error():
    with pytest.raises(TypeError):
        get_transaction_count({"A": None}, "A")


def test_unhashable_account_id_raises_type_error(history):
    with pytest.raises(TypeError):
        get_transaction_count(history, ["A"])
