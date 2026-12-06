import pytest

from rich.control import strip_control_codes


def test_plain_text_unchanged():
    assert strip_control_codes("hello world") == "hello world"




















def test_custom_translate_table():
    assert strip_control_codes("abcabc", {ord("a"): None}) == "bcbc"


def test_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        strip_control_codes(None)


def test_int_raises_attribute_error():
    with pytest.raises(AttributeError):
        strip_control_codes(7)
