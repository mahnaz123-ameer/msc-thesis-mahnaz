import pytest

from click.termui import unstyle


def test_plain_text_unchanged():
    assert unstyle("hello") == "hello"


def test_empty_string():
    assert unstyle("") == ""


def test_removes_foreground_color():
    assert unstyle("\x1b[31mred\x1b[0m") == "red"


def test_removes_bold_and_underline():
    assert unstyle("\x1b[1m\x1b[4mtext\x1b[0m") == "text"


def test_removes_compound_codes():
    assert unstyle("\x1b[1;31;44mx\x1b[0m") == "x"


def test_removes_rgb_color():
    assert unstyle("\x1b[38;2;255;0;0mrgb\x1b[0m") == "rgb"


def test_multiple_segments():
    assert unstyle("\x1b[32mgo\x1b[0m and \x1b[31mstop\x1b[0m") == "go and stop"


def test_only_codes_become_empty():
    assert unstyle("\x1b[0m\x1b[1m") == ""


def test_preserves_whitespace_and_newlines():
    assert unstyle("  \x1b[33m a \n b \x1b[0m  ") == "   a \n b   "


def test_unicode_preserved():
    assert unstyle("\x1b[35mñandú ✓\x1b[0m") == "ñandú ✓"


def test_idempotent():
    once = unstyle("\x1b[31mred\x1b[0m")
    assert unstyle(once) == once


def test_roundtrip_with_click_style():
    import click

    assert unstyle(click.style("hello", fg="green", bold=True)) == "hello"


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        unstyle(None)


def test_bytes_raises_type_error():
    with pytest.raises(TypeError):
        unstyle(b"\x1b[31mx")
