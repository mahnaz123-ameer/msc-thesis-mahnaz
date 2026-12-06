import pytest

from rich.cells import cell_len


def test_ascii_text():
    assert cell_len("hello world") == 11












def test_long_ascii_text_over_cache_threshold():
    assert cell_len("a" * 1000) == 1000




def test_text_just_below_threshold():
    assert cell_len("x" * 511) == 511




def test_latest_unicode_version():
    assert cell_len("中a", unicode_version="latest") == 3


def test_returns_int():
    assert isinstance(cell_len("abc"), int)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        cell_len(None)


def test_int_raises_type_error():
    with pytest.raises(TypeError):
        cell_len(123)
