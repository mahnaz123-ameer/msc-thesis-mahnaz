import pytest

from transactions import get_last_n_transactions


@pytest.fixture
def history():
    return {"A": list(range(1, 16)), "B": [1, 2, 3], "C": []}


def test_default_returns_last_ten(history):
    assert get_last_n_transactions(history, "A") == list(range(6, 16))


def test_fewer_than_n_returns_all(history):
    assert get_last_n_transactions(history, "B") == [1, 2, 3]


def test_custom_n(history):
    assert get_last_n_transactions(history, "A", n=3) == [13, 14, 15]


def test_n_equals_length(history):
    assert get_last_n_transactions(history, "B", n=3) == [1, 2, 3]


def test_n_one(history):
    assert get_last_n_transactions(history, "A", n=1) == [15]


def test_n_zero_returns_all_due_to_slicing(history):
    # txns[-0:] is the same as txns[0:]
    assert get_last_n_transactions(history, "B", n=0) == [1, 2, 3]


def test_negative_n_slices_from_start(history):
    # txns[2:] for n=-2
    assert get_last_n_transactions(history, "B", n=-2) == [3]


def test_empty_list(history):
    assert get_last_n_transactions(history, "C") == []


def test_unknown_account_returns_empty(history):
    assert get_last_n_transactions(history, "Z") == []


def test_empty_history():
    assert get_last_n_transactions({}, "A") == []


def test_returns_new_list(history):
    result = get_last_n_transactions(history, "B")
    result.append(99)
    assert history["B"] == [1, 2, 3]


def test_order_preserved():
    hist = {"A": [{"id": "x"}, {"id": "y"}, {"id": "z"}]}
    assert [t["id"] for t in get_last_n_transactions(hist, "A", n=2)] == ["y", "z"]


def test_non_integer_n_raises_type_error(history):
    with pytest.raises(TypeError):
        get_last_n_transactions(history, "A", n="3")


def test_float_n_raises_type_error(history):
    with pytest.raises(TypeError):
        get_last_n_transactions(history, "A", n=2.5)


def test_history_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_last_n_transactions(None, "A")
