from collections import OrderedDict
import pytest
from requests.utils import from_key_val_list


def test_from_key_val_list_none():
    assert from_key_val_list(None) is None


def test_from_key_val_list_pairs_and_dict():
    res1 = from_key_val_list([("a", 1), ("b", 2)])
    assert isinstance(res1, OrderedDict)
    assert list(res1.items()) == [("a", 1), ("b", 2)]

    res2 = from_key_val_list({"x": "y"})
    assert isinstance(res2, OrderedDict)
    assert res2["x"] == "y"

    assert from_key_val_list([]) == OrderedDict()


@pytest.mark.parametrize("bad", ["string", b"bytes", True, False, 42])
def test_from_key_val_list_invalid_scalar_types(bad):
    with pytest.raises(ValueError, match="cannot encode objects that are not 2-tuples"):
        from_key_val_list(bad)


def test_from_key_val_list_invalid_tuple_length():
    with pytest.raises(ValueError):
        from_key_val_list([("only_one",)])
