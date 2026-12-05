import pytest

from transactions import get_transaction_history


@pytest.fixture
def history():
    return {
        "A": [{"amount": 100, "type": "credit"}, {"amount": 50, "type": "debit"}],
        "B": [],
    }


def test_returns_history_for_account(history):
    assert get_transaction_history(history, "A") == [
        {"amount": 100, "type": "credit"},
        {"amount": 50, "type": "debit"},
    ]


def test_returns_same_list_object(history):
    assert get_transaction_history(history, "A") is history["A"]


def test_empty_history_for_account(history):
    assert get_transaction_history(history, "B") == []


def test_unknown_account_returns_empty_list(history):
    assert get_transaction_history(history, "Z") == []


def test_unknown_account_does_not_add_key(history):
    get_transaction_history(history, "Z")
    assert "Z" not in history


def test_empty_history_dict():
    assert get_transaction_history({}, "A") == []


def test_order_preserved(history):
    result = get_transaction_history(history, "A")
    assert [t["amount"] for t in result] == [100, 50]


def test_non_list_value_returned_as_is():
    assert get_transaction_history({"A": None}, "A") is None


def test_integer_account_id():
    assert get_transaction_history({1: [5]}, 1) == [5]
    assert get_transaction_history({1: [5]}, "1") == []


def test_history_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_transaction_history(None, "A")


def test_unhashable_account_id_raises_type_error(history):
    with pytest.raises(TypeError):
        get_transaction_history(history, ["A"])
