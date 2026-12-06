import pytest

from black.strings import count_chars_in_width




def test_ascii_exact_fit():
    assert count_chars_in_width("hello", 5) == 5


def test_ascii_truncated():
    assert count_chars_in_width("hello world", 5) == 5






def test_negative_width():
    assert count_chars_in_width("abc", -1) == 0








def test_mixed_ascii_and_wide():
    # a(1) + 中(2) + b(1) = 4
    assert count_chars_in_width("a中b", 3) == 2
    assert count_chars_in_width("a中b", 4) == 3




def test_combining_char_zero_width():
    s = "éx"  # e + combining acute + x
    assert count_chars_in_width(s, 2) == 3


def test_large_width():
    s = "x" * 1000
    assert count_chars_in_width(s, 10**6) == 1000


def test_non_string_raises():
    with pytest.raises(TypeError):
        count_chars_in_width(None, 5)
