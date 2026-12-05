import pytest
from requests.utils import to_key_val_list


def test_to_key_val_list_none():
    assert to_key_val_list(None) is None


def test_to_key_val_list_dict_and_list():
    assert to_key_val_list({"a": 1, "b": 2}) == [("a", 1), ("b", 2)]
    assert to_key_val_list([("x", "y")]) == [("x", "y")]
    assert to_key_val_list({}) == []


def test_to_key_val_list_custom_supports_items():
    class CustomMapping:
        def items(self):
            return [("k", "v")]

    assert to_key_val_list(CustomMapping()) == [("k", "v")]


@pytest.mark.parametrize("bad", ["string", b"bytes", True, False, 123])
def test_to_key_val_list_invalid_scalar_types(bad):
    with pytest.raises(ValueError, match="cannot encode objects that are not 2-tuples"):
        to_key_val_list(bad)
