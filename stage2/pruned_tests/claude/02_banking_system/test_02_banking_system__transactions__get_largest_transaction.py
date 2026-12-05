import pytest

from transactions import get_largest_transaction


@pytest.fixture
def history():
    return {
        "ACC001": [
            {"id": 1, "amount": 100},
            {"id": 2, "amount": 5000},
            {"id": 3, "amount": 250},
        ],
        "ACC002": [],
        "ACC003": [{"id": 9, "amount": 42}],
    }


def test_returns_largest(history):
    assert get_largest_transaction(history, "ACC001") == {"id": 2, "amount": 5000}


def test_returns_same_object(history):
    result = get_largest_transaction(history, "ACC001")
    assert result is history["ACC001"][1]


def test_single_transaction(history):
    assert get_largest_transaction(history, "ACC003") == {"id": 9, "amount": 42}


def test_empty_list_returns_none(history):
    assert get_largest_transaction(history, "ACC002") is None


def test_unknown_account_returns_none(history):
    assert get_largest_transaction(history, "NOPE") is None


def test_empty_history_returns_none():
    assert get_largest_transaction({}, "ACC001") is None


def test_tie_returns_first():
    hist = {"A": [{"id": 1, "amount": 10}, {"id": 2, "amount": 10}]}
    assert get_largest_transaction(hist, "A")["id"] == 1


def test_negative_amounts():
    hist = {"A": [{"amount": -50}, {"amount": -10}, {"amount": -100}]}
    assert get_largest_transaction(hist, "A") == {"amount": -10}


def test_float_amounts():
    hist = {"A": [{"amount": 10.5}, {"amount": 10.49}]}
    assert get_largest_transaction(hist, "A") == {"amount": 10.5}


def test_does_not_modify_history(history):
    before = [dict(t) for t in history["ACC001"]]
    get_largest_transaction(history, "ACC001")
    assert history["ACC001"] == before


def test_missing_amount_key_raises_key_error():
    with pytest.raises(KeyError):
        get_largest_transaction({"A": [{"amount": 1}, {"value": 2}]}, "A")


def test_mixed_types_raise_type_error():
    with pytest.raises(TypeError):
        get_largest_transaction({"A": [{"amount": 1}, {"amount": "2"}]}, "A")


def test_history_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_largest_transaction(None, "A")
