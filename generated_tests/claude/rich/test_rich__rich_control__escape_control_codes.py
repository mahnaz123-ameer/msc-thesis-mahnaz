import pytest

from rich.control import escape_control_codes


def test_plain_text_unchanged():
    assert escape_control_codes("hello world") == "hello world"


def test_empty_string():
    assert escape_control_codes("") == ""


def test_backspace_escaped():
    assert escape_control_codes("a\bb") == "a\\bb"


def test_bell_escaped():
    assert escape_control_codes("\a") == "\\a"


def test_vertical_tab_escaped():
    assert escape_control_codes("\v") == "\\v"


def test_form_feed_escaped():
    assert escape_control_codes("\f") == "\\f"


def test_carriage_return_escaped():
    assert escape_control_codes("line\r") == "line\\r"


def test_multiple_control_codes():
    assert escape_control_codes("\a\b\r") == "\\a\\b\\r"


def test_newline_not_escaped():
    assert escape_control_codes("a\nb") == "a\nb"


def test_tab_not_escaped():
    assert escape_control_codes("a\tb") == "a\tb"


def test_unicode_text_unchanged():
    assert escape_control_codes("café 你好") == "café 你好"


def test_custom_translate_table():
    assert escape_control_codes("abc", {ord("b"): "B"}) == "aBc"


def test_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        escape_control_codes(None)


def test_bytes_raise_type_error():
    with pytest.raises(TypeError):
        escape_control_codes(b"\b")
