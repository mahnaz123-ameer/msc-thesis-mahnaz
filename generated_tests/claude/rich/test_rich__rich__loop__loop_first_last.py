import pytest
from rich._loop import loop_first_last


def test_multiple_values():
    assert list(loop_first_last([1, 2, 3])) == [
        (True, False, 1),
        (False, False, 2),
        (False, True, 3),
    ]


def test_single_value_is_first_and_last():
    assert list(loop_first_last(["x"])) == [(True, True, "x")]


def test_two_values():
    assert list(loop_first_last([1, 2])) == [(True, False, 1), (False, True, 2)]


def test_empty():
    assert list(loop_first_last([])) == []


def test_generator_input():
    assert list(loop_first_last(iter("abc"))) == [
        (True, False, "a"),
        (False, False, "b"),
        (False, True, "c"),
    ]


def test_none_values():
    assert list(loop_first_last([None])) == [(True, True, None)]


def test_only_one_first_and_one_last():
    result = list(loop_first_last(range(10)))
    assert sum(1 for f, _, _ in result if f) == 1
    assert sum(1 for _, l, _ in result if l) == 1
    assert [v for _, _, v in result] == list(range(10))


def test_non_iterable_raises():
    with pytest.raises(TypeError):
        list(loop_first_last(None))
