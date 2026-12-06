import pytest

from black.strings import str_width


def test_ascii_string_length():
    assert str_width("hello") == 5






def test_east_asian_wide_characters_count_double():
    assert str_width("日本語") == 6






def test_latin_accented_narrow():
    assert str_width("é") == 1
    assert str_width("café") == 4


def test_combining_character_zero_width():
    assert str_width("é") == 1




def test_long_ascii():
    assert str_width("x" * 1000) == 1000


def test_non_string_raises():
    with pytest.raises((TypeError, AttributeError)):
        str_width(None)


def test_int_raises():
    with pytest.raises((TypeError, AttributeError)):
        str_width(123)
