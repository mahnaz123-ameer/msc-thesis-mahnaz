import pytest

import black.output
from black.output import style_output


@pytest.fixture
def color_on(monkeypatch):
    monkeypatch.setattr(black.output, "_color_enabled", lambda: True)


@pytest.fixture
def color_off(monkeypatch):
    monkeypatch.setattr(black.output, "_color_enabled", lambda: False)


def test_color_disabled_returns_message_unchanged(color_off):
    assert style_output("hello", fg="red", bold=True) == "hello"


def test_color_disabled_ignores_invalid_styles(color_off):
    assert style_output("hello", not_a_style=True) == "hello"


def test_color_enabled_adds_ansi_codes(color_on):
    result = style_output("hello", fg="red")
    assert "hello" in result
    assert "\x1b[" in result
    assert result != "hello"


def test_color_enabled_bold(color_on):
    result = style_output("hi", bold=True)
    assert "\x1b[1m" in result
    assert "hi" in result


def test_color_enabled_resets_at_end(color_on):
    result = style_output("hi", fg="green")
    assert result.endswith("\x1b[0m")


def test_color_enabled_no_styles(color_on):
    result = style_output("plain")
    assert "plain" in result


def test_empty_message(color_off):
    assert style_output("") == ""


def test_empty_message_with_color(color_on):
    result = style_output("", fg="blue")
    assert isinstance(result, str)


def test_invalid_color_raises_when_enabled(color_on):
    with pytest.raises((TypeError, ValueError)):
        style_output("x", fg="not-a-color")


def test_invalid_style_keyword_raises_when_enabled(color_on):
    with pytest.raises(TypeError):
        style_output("x", not_a_style=True)


def test_missing_message_raises():
    with pytest.raises(TypeError):
        style_output()
