from collections import OrderedDict

import pytest
from requests.utils import from_key_val_list


def test_none_returns_none():
    assert from_key_val_list(None) is None


def test_list_of_tuples():
    result = from_key_val_list([("key", "val")])
    assert isinstance(result, OrderedDict)
    assert result == OrderedDict([("key", "val")])


def test_dict_input():
    result = from_key_val_list({"key": "val"})
    assert isinstance(result, OrderedDict)
    assert result == {"key": "val"}


def test_preserves_order():
    pairs = [("b", 1), ("a", 2), ("c", 3)]
    assert list(from_key_val_list(pairs).items()) == pairs


def test_empty_list():
    assert from_key_val_list([]) == OrderedDict()


def test_empty_dict():
    assert from_key_val_list({}) == OrderedDict()


def test_duplicate_keys_last_wins():
    assert from_key_val_list([("a", 1), ("a", 2)]) == {"a": 2}


def test_generator_of_pairs():
    result = from_key_val_list((k, v) for k, v in [("x", 1), ("y", 2)])
    assert result == {"x": 1, "y": 2}


def test_returns_new_object():
    d = {"a": 1}
    result = from_key_val_list(d)
    assert result is not d


@pytest.mark.parametrize("value", ["string", b"bytes", True, False, 1, 0])
def test_scalar_raises_value_error(value):
    with pytest.raises(ValueError, match="cannot encode objects that are not 2-tuples"):
        from_key_val_list(value)


def test_list_of_non_pairs_raises():
    with pytest.raises((ValueError, TypeError)):
        from_key_val_list([1, 2, 3])


def test_list_of_triples_raises():
    with pytest.raises(ValueError):
        from_key_val_list([("a", 1, 2)])
