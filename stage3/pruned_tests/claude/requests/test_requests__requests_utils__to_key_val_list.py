from collections import OrderedDict

import pytest
from requests.utils import to_key_val_list


def test_none_returns_none():
    assert to_key_val_list(None) is None


def test_dict():
    assert to_key_val_list({"key": "val"}) == [("key", "val")]


def test_list_of_tuples():
    assert to_key_val_list([("key", "val")]) == [("key", "val")]


def test_ordered_dict_preserves_order():
    od = OrderedDict([("b", 1), ("a", 2)])
    assert to_key_val_list(od) == [("b", 1), ("a", 2)]


def test_tuple_of_tuples():
    assert to_key_val_list((("a", 1), ("b", 2))) == [("a", 1), ("b", 2)]


def test_empty_dict():
    assert to_key_val_list({}) == []


def test_empty_list():
    assert to_key_val_list([]) == []


def test_returns_list_type():
    assert isinstance(to_key_val_list({"a": 1}), list)


def test_returns_new_list():
    original = [("a", 1)]
    result = to_key_val_list(original)
    assert result == original
    assert result is not original


@pytest.mark.parametrize("value", ["string", b"bytes", True, 1])
def test_scalar_raises_value_error(value):
    with pytest.raises(ValueError, match="cannot encode objects that are not 2-tuples"):
        to_key_val_list(value)
