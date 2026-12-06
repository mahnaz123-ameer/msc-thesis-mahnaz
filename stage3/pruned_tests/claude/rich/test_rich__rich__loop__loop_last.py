import pytest
from rich._loop import loop_last


def test_multiple_values():
    assert list(loop_last([1, 2, 3])) == [(False, 1), (False, 2), (True, 3)]


def test_single_value():
    assert list(loop_last(["a"])) == [(True, "a")]


def test_empty():
    assert list(loop_last([])) == []


def test_generator_input():
    assert list(loop_last(x for x in "ab")) == [(False, "a"), (True, "b")]


def test_tuple_input():
    assert list(loop_last((1, 2))) == [(False, 1), (True, 2)]


def test_values_preserved_in_order():
    data = list(range(20))
    assert [v for _, v in loop_last(data)] == data


def test_exactly_one_last():
    assert sum(1 for last, _ in loop_last(range(5)) if last) == 1


def test_non_iterable_raises():
    with pytest.raises(TypeError):
        list(loop_last(3.14))
