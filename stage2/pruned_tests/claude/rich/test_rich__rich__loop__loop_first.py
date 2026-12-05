import pytest
from rich._loop import loop_first


def test_multiple_values():
    assert list(loop_first([1, 2, 3])) == [(True, 1), (False, 2), (False, 3)]


def test_single_value():
    assert list(loop_first(["a"])) == [(True, "a")]


def test_empty():
    assert list(loop_first([])) == []


def test_string_iterable():
    assert list(loop_first("ab")) == [(True, "a"), (False, "b")]


def test_generator_input():
    assert list(loop_first(x * 2 for x in range(3))) == [(True, 0), (False, 2), (False, 4)]


def test_none_values_preserved():
    assert list(loop_first([None, None])) == [(True, None), (False, None)]


def test_is_lazy():
    gen = loop_first(iter(range(10**9)))
    assert next(iter(gen)) == (True, 0)


def test_non_iterable_raises():
    with pytest.raises(TypeError):
        list(loop_first(5))
