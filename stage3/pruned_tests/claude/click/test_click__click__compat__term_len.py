import pytest

from click._compat import term_len


def test_plain_text_length():
    assert term_len("hello") == 5










def test_multiple_styled_segments():
    value = "\x1b[31mab\x1b[0m-\x1b[32mcd\x1b[0m"
    assert term_len(value) == 5










def test_returns_int():
    assert isinstance(term_len("abc"), int)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        term_len(None)


def test_int_raises_type_error():
    with pytest.raises(TypeError):
        term_len(42)
