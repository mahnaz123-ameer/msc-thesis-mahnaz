import pytest

from click.core import batch


def test_even_split():
    assert batch([1, 2, 3, 4, 5, 6], 2) == [(1, 2), (3, 4), (5, 6)]


def test_batch_size_three():
    assert batch(range(6), 3) == [(0, 1, 2), (3, 4, 5)]


def test_incomplete_trailing_batch_is_dropped():
    assert batch([1, 2, 3, 4, 5], 2) == [(1, 2), (3, 4)]


def test_batch_size_one():
    assert batch("abc", 1) == [("a",), ("b",), ("c",)]


def test_batch_size_equal_to_length():
    assert batch([1, 2, 3], 3) == [(1, 2, 3)]


def test_batch_size_larger_than_length():
    assert batch([1, 2], 5) == []


def test_empty_iterable():
    assert batch([], 2) == []


def test_generator_input():
    gen = (x * 10 for x in range(4))
    assert batch(gen, 2) == [(0, 10), (20, 30)]


def test_string_input():
    assert batch("abcdef", 2) == [("a", "b"), ("c", "d"), ("e", "f")]


def test_returns_list_of_tuples():
    result = batch([1, 2, 3, 4], 2)
    assert isinstance(result, list)
    assert all(isinstance(item, tuple) for item in result)


def test_preserves_order():
    data = list(range(10))
    flattened = [x for group in batch(data, 5) for x in group]
    assert flattened == data


def test_mixed_types():
    assert batch([1, "a", None, 2.5], 2) == [(1, "a"), (None, 2.5)]


def test_batch_size_zero_returns_empty():
    assert batch([1, 2, 3], 0) == []


def test_negative_batch_size_returns_empty():
    assert batch([1, 2, 3], -1) == []


def test_none_iterable_raises_type_error():
    with pytest.raises(TypeError):
        batch(None, 2)


def test_non_iterable_raises_type_error():
    with pytest.raises(TypeError):
        batch(42, 2)


def test_string_batch_size_raises_type_error():
    with pytest.raises(TypeError):
        batch([1, 2, 3], "2")


def test_float_batch_size_raises_type_error():
    with pytest.raises(TypeError):
        batch([1, 2, 3], 1.5)
