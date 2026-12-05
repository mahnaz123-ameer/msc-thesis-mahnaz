import types

import pytest
from requests.utils import iter_slices


def test_returns_generator():
    assert isinstance(iter_slices("abc", 1), types.GeneratorType)


def test_string_even_split():
    assert list(iter_slices("abcdef", 2)) == ["ab", "cd", "ef"]


def test_string_uneven_split():
    assert list(iter_slices("abcde", 2)) == ["ab", "cd", "e"]


def test_bytes_split():
    assert list(iter_slices(b"abcdef", 4)) == [b"abcd", b"ef"]


def test_slice_length_larger_than_string():
    assert list(iter_slices("abc", 10)) == ["abc"]


def test_slice_length_equal_to_string():
    assert list(iter_slices("abc", 3)) == ["abc"]


def test_slice_length_one():
    assert list(iter_slices("abc", 1)) == ["a", "b", "c"]


def test_slice_length_none_returns_whole():
    assert list(iter_slices("abcdef", None)) == ["abcdef"]


def test_slice_length_zero_returns_whole():
    assert list(iter_slices("abcdef", 0)) == ["abcdef"]


def test_negative_slice_length_returns_whole():
    assert list(iter_slices("abcdef", -1)) == ["abcdef"]


def test_empty_string():
    assert list(iter_slices("", 3)) == []


def test_empty_bytes():
    assert list(iter_slices(b"", 3)) == []


def test_concatenation_roundtrip():
    s = "the quick brown fox"
    assert "".join(iter_slices(s, 4)) == s


def test_invalid_input_raises():
    with pytest.raises(TypeError):
        list(iter_slices(12345, 2))
