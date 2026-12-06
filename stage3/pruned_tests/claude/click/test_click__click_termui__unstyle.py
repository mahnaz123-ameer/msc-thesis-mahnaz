import pytest

from click.termui import unstyle


def test_plain_text_unchanged():
    assert unstyle("hello") == "hello"




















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
