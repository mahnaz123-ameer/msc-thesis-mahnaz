from collections.abc import Sequence
from typing import Iterator, TypeVar
import pytest

from black.lines import enumerate_reversed


def test_enumerate_reversed_normal_list() -> None:
    seq = ["a", "b", "c"]
    result = list(enumerate_reversed(seq))
    expected = [(2, "c"), (1, "b"), (0, "a")]
    assert result == expected


def test_enumerate_reversed_tuple() -> None:
    seq = (10, 20, 30, 40)
    result = list(enumerate_reversed(seq))
    expected = [(3, 40), (2, 30), (1, 20), (0, 10)]
    assert result == expected


def test_enumerate_reversed_string() -> None:
    seq = "hello"
    result = list(enumerate_reversed(seq))
    expected = [(4, "o"), (3, "l"), (2, "l"), (1, "e"), (0, "h")]
    assert result == expected


def test_enumerate_reversed_empty_sequence() -> None:
    seq: list[int] = []
    result = list(enumerate_reversed(seq))
    assert result == []


def test_enumerate_reversed_single_element() -> None:
    seq = [42]
    result = list(enumerate_reversed(seq))
    expected = [(0, 42)]
    assert result == expected


def test_enumerate_reversed_invalid_input_type() -> None:
    # Passing an integer which is not a Sequence should raise a TypeError
    with pytest.raises(TypeError):
        list(enumerate_reversed(123))  # type: ignore[arg-type]
