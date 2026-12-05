import pytest

from click._compat import strip_ansi


def test_plain_text_unchanged():
    assert strip_ansi("hello world") == "hello world"


def test_empty_string():
    assert strip_ansi("") == ""


def test_removes_simple_color_code():
    assert strip_ansi("\x1b[31mred\x1b[0m") == "red"


def test_removes_compound_style_code():
    assert strip_ansi("\x1b[1;32mbold green\x1b[0m") == "bold green"


def test_removes_multiple_codes_in_middle():
    value = "a\x1b[1mb\x1b[22mc\x1b[4md\x1b[0m"
    assert strip_ansi(value) == "abcd"


def test_removes_reset_only():
    assert strip_ansi("\x1b[0m") == ""


def test_removes_cursor_codes():
    assert strip_ansi("\x1b[?25lhidden\x1b[?25h") == "hidden"


def test_removes_code_without_params():
    assert strip_ansi("\x1b[mtext") == "text"


def test_removes_256_color_code():
    assert strip_ansi("\x1b[38;5;196mred\x1b[39m") == "red"


def test_unicode_text_preserved():
    assert strip_ansi("\x1b[34mhéllo ✓\x1b[0m") == "héllo ✓"


def test_newlines_preserved():
    assert strip_ansi("\x1b[31mline1\nline2\x1b[0m\n") == "line1\nline2\n"


def test_bare_escape_without_bracket_not_removed():
    assert strip_ansi("\x1bhello") == "\x1bhello"


def test_bracket_text_without_escape_unchanged():
    assert strip_ansi("[31mnot ansi") == "[31mnot ansi"


def test_returns_str():
    assert isinstance(strip_ansi("\x1b[31mx\x1b[0m"), str)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        strip_ansi(None)


def test_bytes_raises_type_error():
    with pytest.raises(TypeError):
        strip_ansi(b"\x1b[31mred\x1b[0m")
