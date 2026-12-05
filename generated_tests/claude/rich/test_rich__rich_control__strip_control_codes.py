import pytest

from rich.control import strip_control_codes


def test_plain_text_unchanged():
    assert strip_control_codes("hello world") == "hello world"


def test_empty_string():
    assert strip_control_codes("") == ""


def test_backspace_removed():
    assert strip_control_codes("a\bb") == "ab"


def test_bell_removed():
    assert strip_control_codes("ding\a") == "ding"


def test_vertical_tab_and_form_feed_removed():
    assert strip_control_codes("a\vb\fc") == "abc"


def test_carriage_return_removed():
    assert strip_control_codes("line\r") == "line"


def test_only_control_codes_gives_empty():
    assert strip_control_codes("\a\b\v\f\r") == ""


def test_newline_kept():
    assert strip_control_codes("a\nb") == "a\nb"


def test_tab_kept():
    assert strip_control_codes("a\tb") == "a\tb"


def test_unicode_text_unchanged():
    assert strip_control_codes("ünïcödé ✓") == "ünïcödé ✓"


def test_custom_translate_table():
    assert strip_control_codes("abcabc", {ord("a"): None}) == "bcbc"


def test_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        strip_control_codes(None)


def test_int_raises_attribute_error():
    with pytest.raises(AttributeError):
        strip_control_codes(7)
