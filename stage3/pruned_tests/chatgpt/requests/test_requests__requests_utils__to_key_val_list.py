from requests.utils import to_key_val_list
import pytest
def test_none_returns_none():
    assert to_key_val_list(None) is None
def test_dict_returns_pairs():
    assert to_key_val_list({"a":1,"b":2}) == [("a",1),("b",2)]
def test_empty_dict_returns_empty_list():
    assert to_key_val_list({}) == []
def test_list_pairs_preserved():
    pairs=[("x",1),("y",2)]; assert to_key_val_list(pairs) == pairs
def test_tuple_pairs_preserved_as_list():
    assert to_key_val_list((("x",1),)) == [("x",1)]
def test_generator_pairs_consumed():
    assert to_key_val_list(iter([("a",1)])) == [("a",1)]
def test_invalid_integer_raises():
    with pytest.raises(ValueError): to_key_val_list(3)
def test_invalid_string_raises():
    with pytest.raises(ValueError): to_key_val_list("ab")
def test_empty_tuple_returns_empty_list():
    assert to_key_val_list(()) == []
def test_duplicate_keys_kept_in_sequence():
    assert to_key_val_list([("a",1),("a",2)]) == [("a",1),("a",2)]
