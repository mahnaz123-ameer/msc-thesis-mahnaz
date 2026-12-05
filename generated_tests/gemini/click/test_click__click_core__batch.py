from itertools import repeat
import collections.abc as cabc
import pytest

from click.core import batch


def test_batch_normal():
    # Normal case: evenly divisible
    iterable = [1, 2, 3, 4, 5, 6]
    result = batch(iterable, 2)
    assert result == [(1, 2), (3, 4), (5, 6)]


def test_batch_uneven():
    # Normal case: not evenly divisible (uses strict=False, discards remainder)
    iterable = [1, 2, 3, 4, 5]
    result = batch(iterable, 2)
    assert result == [(1, 2), (3, 4)]


def test_batch_size_larger_than_iterable():
    # Edge case: batch size greater than total elements
    iterable = [1, 2]
    result = batch(iterable, 5)
    assert result == []


def test_batch_size_one():
    # Edge case: batch size of 1
    iterable = [1, 2, 3]
    result = batch(iterable, 1)
    assert result == [(1,), (2,), (3,)]


def test_batch_empty_iterable():
    # Edge case: empty iterable
    iterable = []
    result = batch(iterable, 3)
    assert result == []


def test_batch_different_iterables():
    # Edge case: works with generators and other iterables
    gen = (x for x in range(6))
    result = batch(gen, 3)
    assert result == [(0, 1, 2), (3, 4, 5)]


def test_batch_invalid_batch_size_zero():
    # Invalid input: batch_size of 0 causes ValueError in zip/repeat
    with pytest.raises(ValueError):
        batch([1, 2, 3], 0)


def test_batch_invalid_batch_size_negative():
    # Invalid input: negative batch_size causes ValueError in repeat
    with pytest.raises(ValueError):
        batch([1, 2, 3], -1)


def test_batch_invalid_non_integer_batch_size():
    # Invalid input: non-integer batch_size raises TypeError
    with pytest.raises(TypeError):
        batch([1, 2, 3], "2")  # type: ignore
