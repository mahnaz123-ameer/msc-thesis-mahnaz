import pytest
from rich._loop import loop_first_last


def test_loop_first_last_multiple_items():
    assert list(loop_first_last(["a", "b", "c"])) == [
        (True, False, "a"),
        (False, False, "b"),
        (False, True, "c"),
    ]


def test_loop_first_last_two_items():
    assert list(loop_first_last([1, 2])) == [
        (True, False, 1),
        (False, True, 2),
    ]


def test_loop_first_last_single_item():
    assert list(loop_first_last(["only"])) == [(True, True, "only")]


def test_loop_first_last_empty():
    assert list(loop_first_last([])) == []


def test_loop_first_last_generator():
    gen = (i for i in range(3))
    assert list(loop_first_last(gen)) == [
        (True, False, 0),
        (False, False, 1),
        (False, True, 2),
    ]


def test_loop_first_last_invalid_non_iterable():
    with pytest.raises(TypeError):
        list(loop_first_last(None))
