import pytest

from click.termui import style

RESET = "\033[0m"


def test_plain_text_with_reset():
    assert style("hi") == "hi" + RESET


def test_no_reset():
    assert style("hi", reset=False) == "hi"


def test_fg_named_color():
    assert style("x", fg="red") == "\033[31mx" + RESET


def test_bg_named_color():
    assert style("x", bg="green") == "\033[42mx" + RESET


def test_bright_color():
    assert style("x", fg="bright_red") == "\033[91mx" + RESET


def test_reset_color_name():
    assert style("x", fg="reset") == "\033[39mx" + RESET


def test_256_color_fg():
    assert style("x", fg=117) == "\033[38;5;117mx" + RESET


def test_256_color_bg():
    assert style("x", bg=117) == "\033[48;5;117mx" + RESET


def test_256_color_zero_not_ignored():
    assert style("x", fg=0) == "\033[38;5;0mx" + RESET


def test_rgb_color_fg():
    assert style("x", fg=(255, 12, 128)) == "\033[38;2;255;12;128mx" + RESET


def test_rgb_color_bg():
    assert style("x", bg=(1, 2, 3)) == "\033[48;2;1;2;3mx" + RESET


@pytest.mark.parametrize(
    "kwarg,on,off",
    [
        ("bold", 1, 22),
        ("dim", 2, 22),
        ("underline", 4, 24),
        ("overline", 53, 55),
        ("italic", 3, 23),
        ("blink", 5, 25),
        ("reverse", 7, 27),
        ("strikethrough", 9, 29),
    ],
)
def test_style_flags(kwarg, on, off):
    assert style("x", **{kwarg: True}) == f"\033[{on}mx" + RESET
    assert style("x", **{kwarg: False}) == f"\033[{off}mx" + RESET


def test_combined_order():
    result = style("x", fg="blue", bg="white", bold=True, underline=True)
    assert result == "\033[34m\033[47m\033[1m\033[4mx" + RESET


def test_non_string_text_converted():
    assert style(42) == "42" + RESET
    assert style(None, reset=False) == "None"


def test_empty_text():
    assert style("", fg="red") == "\033[31m" + RESET


def test_invalid_color_name():
    with pytest.raises(ValueError):
        style("x", fg="not_a_color")


def test_invalid_256_out_of_range():
    with pytest.raises(ValueError):
        style("x", fg=256)


def test_invalid_negative_int():
    with pytest.raises(ValueError):
        style("x", bg=-1)


def test_invalid_rgb_out_of_range():
    with pytest.raises(ValueError):
        style("x", fg=(256, 0, 0))


def test_invalid_rgb_wrong_length():
    with pytest.raises(ValueError):
        style("x", fg=(1, 2))
