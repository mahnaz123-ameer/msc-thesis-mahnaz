from collections import deque

import pytest

from fastapi._compat.shared import value_is_sequence


@pytest.mark.parametrize(
    "value",
    [[1, 2], (1, 2), {1, 2}, frozenset({1}), deque([1, 2])],
)
def test_sequence_like_values_are_true(value):
    assert value_is_sequence(value) is True


@pytest.mark.parametrize("value", [[], (), set(), frozenset(), deque()])
def test_empty_sequences_are_true(value):
    assert value_is_sequence(value) is True


def test_nested_list_is_true():
    assert value_is_sequence([[1], [2]]) is True


def test_string_is_false():
    assert value_is_sequence("abc") is False


def test_empty_string_is_false():
    assert value_is_sequence("") is False


def test_bytes_is_false():
    assert value_is_sequence(b"abc") is False


def test_dict_is_false():
    assert value_is_sequence({"a": 1}) is False


@pytest.mark.parametrize("value", [None, 0, 1.5, True, object()])
def test_scalars_are_false(value):
    assert value_is_sequence(value) is False


def test_generator_is_false():
    assert value_is_sequence(x for x in range(3)) is False


def test_dict_keys_view_is_false():
    assert value_is_sequence({"a": 1}.keys()) is False


def test_list_subclass_is_true():
    class MyList(list):
        pass

    assert value_is_sequence(MyList([1])) is True


def test_str_subclass_is_false():
    class MyStr(str):
        pass

    assert value_is_sequence(MyStr("x")) is False


def test_returns_bool():
    assert isinstance(value_is_sequence([1]), bool)
