import pytest

from rich.control import escape_control_codes


def test_plain_text_unchanged():
    assert escape_control_codes("hello world") == "hello world"






















def test_custom_translate_table():
    assert escape_control_codes("abc", {ord("b"): "B"}) == "aBc"


def test_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        escape_control_codes(None)


def test_bytes_raise_type_error():
    with pytest.raises(TypeError):
        escape_control_codes(b"\b")
