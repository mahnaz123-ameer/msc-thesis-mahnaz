import types

import pytest

from black.lines import enumerate_reversed


def test_list():
    assert list(enumerate_reversed(["a", "b", "c"])) == [(2, "c"), (1, "b"), (0, "a")]


def test_matches_reversed_enumerate():
    seq = [10, 20, 30, 40]
    assert list(enumerate_reversed(seq)) == list(reversed(list(enumerate(seq))))


def test_empty_sequence():
    assert list(enumerate_reversed([])) == []


def test_single_element():
    assert list(enumerate_reversed(["x"])) == [(0, "x")]


def test_string_sequence():
    assert list(enumerate_reversed("ab")) == [(1, "b"), (0, "a")]


def test_tuple_and_range():
    assert list(enumerate_reversed((1, 2))) == [(1, 2), (0, 1)]
    assert list(enumerate_reversed(range(3))) == [(2, 2), (1, 1), (0, 0)]


def test_returns_lazy_generator():
    gen = enumerate_reversed([1, 2, 3])
    assert isinstance(gen, types.GeneratorType)
    assert next(gen) == (2, 3)


def test_duplicate_elements_keep_their_indices():
    assert list(enumerate_reversed([1, 1])) == [(1, 1), (0, 1)]


def test_none_elements():
    assert list(enumerate_reversed([None, None])) == [(1, None), (0, None)]


def test_non_sequence_raises_type_error():
    with pytest.raises(TypeError):
        list(enumerate_reversed(5))


def test_set_without_reversed_raises_type_error():
    with pytest.raises(TypeError):
        list(enumerate_reversed({1, 2}))


def test_generator_input_raises_type_error():
    with pytest.raises(TypeError):
        list(enumerate_reversed(x for x in range(3)))
