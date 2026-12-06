import pytest
from rich._loop import loop_first


def test_loop_first_multiple_items():
    assert list(loop_first(["a", "b", "c"])) == [
        (True, "a"),
        (False, "b"),
        (False, "c"),
    ]


def test_loop_first_single_item():
    assert list(loop_first([42])) == [(True, 42)]


def test_loop_first_empty():
    assert list(loop_first([])) == []


def test_loop_first_generator():
    gen = (x * 2 for x in range(3))
    assert list(loop_first(gen)) == [(True, 0), (False, 2), (False, 4)]


def test_loop_first_invalid_non_iterable():
    with pytest.raises(TypeError):
        list(loop_first(123))
