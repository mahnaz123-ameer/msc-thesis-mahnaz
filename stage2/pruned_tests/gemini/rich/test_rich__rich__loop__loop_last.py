import pytest
from rich._loop import loop_last


def test_loop_last_multiple_items():
    assert list(loop_last(["a", "b", "c"])) == [
        (False, "a"),
        (False, "b"),
        (True, "c"),
    ]


def test_loop_last_single_item():
    assert list(loop_last([99])) == [(True, 99)]


def test_loop_last_empty():
    assert list(loop_last([])) == []


def test_loop_last_generator():
    gen = (x for x in "xy")
    assert list(loop_last(gen)) == [(False, "x"), (True, "y")]


def test_loop_last_invalid_non_iterable():
    with pytest.raises(TypeError):
        list(loop_last(42))
