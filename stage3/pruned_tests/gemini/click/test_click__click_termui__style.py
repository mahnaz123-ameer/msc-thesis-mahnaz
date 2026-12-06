import pytest

from click.termui import style


def test_style_foreground_background_and_reset():
    styled = style("hello", fg="green", bg="black")
    assert styled.startswith("\033[")
    assert "hello" in styled
    assert styled.endswith("\033[0m")

    no_reset = style("hello", fg="red", reset=False)
    assert no_reset.startswith("\033[")
    assert no_reset.endswith("hello")


def test_style_256_color_and_rgb_tuple():
    palette_zero = style("zero", fg=0)
    assert "\033[38;5;0m" in palette_zero
    assert "zero" in palette_zero

    rgb_styled = style("rgb", fg=(255, 12, 128), bg=(10, 20, 30))
    assert "\033[38;2;255;12;128m" in rgb_styled
    assert "\033[48;2;10;20;30m" in rgb_styled


def test_style_flags_enable_and_disable():
    enabled = style(
        "text",
        bold=True,
        dim=True,
        underline=True,
        overline=True,
        italic=True,
        blink=True,
        reverse=True,
        strikethrough=True,
    )
    for code in ("1m", "2m", "4m", "53m", "3m", "5m", "7m", "9m"):
        assert code in enabled

    disabled = style(
        "text",
        bold=False,
        dim=False,
        underline=False,
        overline=False,
        italic=False,
        blink=False,
        reverse=False,
        strikethrough=False,
    )
    for code in ("22m", "24m", "55m", "23m", "25m", "27m", "29m"):
        assert code in disabled


def test_style_non_string_text_and_empty_or_no_options_edge_cases():
    assert style(12345, reset=False) == "12345"
    assert style("", fg="cyan", reset=False).endswith("")
    assert style("plain", reset=False) == "plain"
    assert style("plain", reset=True) == "plain\033[0m"


def test_style_invalid_colors_raise_value_error():
    with pytest.raises(ValueError):
        style("bad", fg="not_a_real_color")

    with pytest.raises(ValueError):
        style("bad", fg=256)

    with pytest.raises(ValueError):
        style("bad", fg=-1)

    with pytest.raises(ValueError):
        style("bad", bg=(256, 0, 0))
