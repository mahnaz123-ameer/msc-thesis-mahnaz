import pytest
from requests.utils import iter_slices


def test_iter_slices_normal_str_and_bytes():
    assert list(iter_slices("abcdefg", 3)) == ["abc", "def", "g"]
    assert list(iter_slices(b"12345", 2)) == [b"12", b"34", b"5"]


def test_iter_slices_length_larger_than_string():
    assert list(iter_slices("abc", 10)) == ["abc"]


@pytest.mark.parametrize("slice_len", [None, 0, -5])
def test_iter_slices_none_or_non_positive_yields_whole_string(slice_len):
    assert list(iter_slices("hello", slice_len)) == ["hello"]


def test_iter_slices_empty_string():
    assert list(iter_slices("", 3)) == []
    assert list(iter_slices(b"", None)) == []
