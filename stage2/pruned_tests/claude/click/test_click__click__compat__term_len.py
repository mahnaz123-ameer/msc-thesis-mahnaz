import pytest

from click._compat import term_len


def test_plain_text_length():
    assert term_len("hello") == 5


def test_empty_string():
    assert term_len("") == 0


def test_ansi_codes_not_counted():
    assert term_len("\x1b[31mred\x1b[0m") == 3


def test_only_ansi_codes():
    assert term_len("\x1b[1m\x1b[0m") == 0


def test_compound_codes():
    assert term_len("\x1b[1;4;32mabc\x1b[0m") == 3


def test_multiple_styled_segments():
    value = "\x1b[31mab\x1b[0m-\x1b[32mcd\x1b[0m"
    assert term_len(value) == 5


def test_spaces_and_newlines_counted():
    assert term_len("a b\n") == 4


def test_unicode_characters_counted_as_code_points():
    assert term_len("héllo") == 5


def test_cursor_control_code_not_counted():
    assert term_len("\x1b[?25lab") == 2


def test_partial_escape_is_counted():
    assert term_len("\x1b") == 1


def test_returns_int():
    assert isinstance(term_len("abc"), int)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        term_len(None)


def test_int_raises_type_error():
    with pytest.raises(TypeError):
        term_len(42)
