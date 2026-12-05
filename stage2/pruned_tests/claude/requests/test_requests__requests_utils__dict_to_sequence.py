from collections import OrderedDict

import pytest
from requests.utils import dict_to_sequence


def test_dict_returns_items():
    d = {"a": 1, "b": 2}
    assert list(dict_to_sequence(d)) == [("a", 1), ("b", 2)]


def test_dict_returns_items_view():
    d = {"a": 1}
    result = dict_to_sequence(d)
    assert type(result) is type(d.items())


def test_empty_dict():
    assert list(dict_to_sequence({})) == []


def test_ordered_dict_preserves_order():
    d = OrderedDict([("z", 1), ("a", 2)])
    assert list(dict_to_sequence(d)) == [("z", 1), ("a", 2)]


def test_custom_object_with_items_method():
    class Mapping:
        def items(self):
            return [("k", "v")]

    assert list(dict_to_sequence(Mapping())) == [("k", "v")]


def test_list_of_tuples_returned_unchanged():
    seq = [("a", 1), ("b", 2)]
    assert dict_to_sequence(seq) is seq


def test_tuple_of_tuples_returned_unchanged():
    seq = (("a", 1),)
    assert dict_to_sequence(seq) is seq


def test_empty_list_returned_unchanged():
    seq = []
    assert dict_to_sequence(seq) is seq


def test_generator_returned_unchanged():
    gen = ((k, v) for k, v in [("a", 1)])
    assert dict_to_sequence(gen) is gen


def test_string_returned_unchanged():
    assert dict_to_sequence("abc") == "abc"


def test_none_returned_unchanged():
    assert dict_to_sequence(None) is None


def test_items_view_reflects_dict_changes():
    d = {"a": 1}
    result = dict_to_sequence(d)
    d["b"] = 2
    assert ("b", 2) in result


def test_dict_with_mixed_key_types():
    d = {1: "one", "two": 2, (3,): None}
    assert set(dict_to_sequence(d)) == {(1, "one"), ("two", 2), ((3,), None)}


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        dict_to_sequence()
