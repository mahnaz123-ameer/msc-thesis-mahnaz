from requests.utils import iter_slices
import pytest
def test_slices_default_length():
    assert list(iter_slices("abcdef",None)) == ["abcdef"]
def test_slices_length_two():
    assert list(iter_slices("abcdef",2)) == ["ab","cd","ef"]
def test_slices_remainder():
    assert list(iter_slices("abcde",2)) == ["ab","cd","e"]
def test_slices_longer_than_input():
    assert list(iter_slices("abc",10)) == ["abc"]
def test_slices_empty_string():
    assert list(iter_slices("",2)) == []
def test_slices_one_character():
    assert list(iter_slices("abc",1)) == ["a","b","c"]
def test_slices_bytes():
    assert list(iter_slices(b"abcd",2)) == [b"ab",b"cd"]
def test_slices_none_length():
    assert list(iter_slices("abc",None)) == ["abc"]
def test_slices_zero_length_raises():
    assert list(iter_slices("abc",0)) == ["abc"]
def test_slices_negative_length_raises():
    assert list(iter_slices("abc",-1)) == ["abc"]
