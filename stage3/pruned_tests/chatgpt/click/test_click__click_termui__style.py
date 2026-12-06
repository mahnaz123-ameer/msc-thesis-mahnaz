import pytest

from click.termui import style


def test_style_plain_text_without_options():
    assert style("Hello") == "Hello\x1b[0m"




def test_style_non_string_text_is_converted_to_string():
    assert style(123) == "123\x1b[0m"
    assert style(None) == "None\x1b[0m"
    assert style(["a", "b"]) == "['a', 'b']\x1b[0m"


def test_style_with_foreground_named_color():
    assert style("Hello", fg="red") == "\x1b[31mHello\x1b[0m"


def test_style_with_background_named_color():
    assert style("Hello", bg="blue") == "\x1b[44mHello\x1b[0m"


def test_style_with_foreground_and_background_colors():
    assert style("Hello", fg="green", bg="yellow") == (
        "\x1b[32m\x1b[43mHello\x1b[0m"
    )


@pytest.mark.parametrize(
    ("color", "expected"),
    [
        ("black", 30),
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    ],
)
def test_style_supported_foreground_color_names(color, expected):
    assert style("X", fg=color) == f"\x1b[{expected}mX\x1b[0m"


@pytest.mark.parametrize(
    ("color", "expected"),
    [
        ("black", 40),
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    ],
)
def test_style_supported_background_color_names(color, expected):
    assert style("X", bg=color) == f"\x1b[{expected}mX\x1b[0m"


def test_style_reset_color_name():
    assert style("X", fg="reset") == "\x1b[39mX\x1b[0m"
    assert style("X", bg="reset") == "\x1b[49mX\x1b[0m"


@pytest.mark.parametrize(
    ("color", "expected"),
    [
        (0, "\x1b[38;5;0m"),
        
        
        
        
    ],
)
def test_style_foreground_256_color_values(color, expected):
    assert style("X", fg=color) == f"{expected}X\x1b[0m"


@pytest.mark.parametrize(
    ("color", "expected"),
    [
        (0, "\x1b[48;5;0m"),
        
        
        
        
    ],
)
def test_style_background_256_color_values(color, expected):
    assert style("X", bg=color) == f"{expected}X\x1b[0m"


def test_style_foreground_rgb_color():
    assert style("X", fg=(255, 12, 128)) == "\x1b[38;2;255;12;128mX\x1b[0m"


def test_style_background_rgb_color():
    assert style("X", bg=(255, 12, 128)) == "\x1b[48;2;255;12;128mX\x1b[0m"


def test_style_rgb_color_with_boundary_values():
    assert style("X", fg=(0, 0, 0)) == "\x1b[38;2;0;0;0mX\x1b[0m"
    assert style("X", bg=(255, 255, 255)) == (
        "\x1b[48;2;255;255;255mX\x1b[0m"
    )


@pytest.mark.parametrize(
    ("option", "code"),
    [
        ("bold", 1),
        ("dim", 2),
        ("underline", 4),
        ("overline", 53),
        ("italic", 3),
        ("blink", 5),
        ("reverse", 7),
        ("strikethrough", 9),
    ],
)
def test_style_enables_text_attributes(option, code):
    assert style("X", **{option: True}) == f"\x1b[{code}mX\x1b[0m"


@pytest.mark.parametrize(
    ("option", "code"),
    [
        ("bold", 22),
        ("dim", 22),
        ("underline", 24),
        ("overline", 55),
        ("italic", 23),
        ("blink", 25),
        ("reverse", 27),
        ("strikethrough", 29),
    ],
)
def test_style_disables_text_attributes(option, code):
    assert style("X", **{option: False}) == f"\x1b[{code}mX\x1b[0m"


def test_style_explicit_false_is_not_ignored():
    assert style("X", bold=False) == "\x1b[22mX\x1b[0m"
    assert style("X", underline=False) == "\x1b[24mX\x1b[0m"


def test_style_none_attributes_are_ignored():
    assert style(
        "X",
        fg=None,
        bg=None,
        bold=None,
        dim=None,
        underline=None,
        overline=None,
        italic=None,
        blink=None,
        reverse=None,
        strikethrough=None,
    ) == "X\x1b[0m"


def test_style_combines_multiple_attributes_in_order():
    assert style(
        "Hello",
        fg="red",
        bg="blue",
        bold=True,
        underline=True,
        italic=True,
    ) == "\x1b[31m\x1b[44m\x1b[1m\x1b[4m\x1b[3mHello\x1b[0m"


def test_style_all_attributes_enabled():
    assert style(
        "X",
        bold=True,
        dim=True,
        underline=True,
        overline=True,
        italic=True,
        blink=True,
        reverse=True,
        strikethrough=True,
    ) == (
        "\x1b[1m\x1b[2m\x1b[4m\x1b[53m"
        "\x1b[3m\x1b[5m\x1b[7m\x1b[9mX\x1b[0m"
    )


def test_style_reset_enabled_by_default():
    assert style("Hello", fg="green").endswith("\x1b[0m")


def test_style_reset_false_omits_reset_code():
    assert style("Hello", fg="green", reset=False) == "\x1b[32mHello"


def test_style_reset_false_without_other_options():
    assert style("Hello", reset=False) == "Hello"


def test_style_reset_false_with_attributes():
    assert style("Hello", bold=True, underline=True, reset=False) == (
        "\x1b[1m\x1b[4mHello"
    )


def test_style_reset_false_with_colors_and_attributes():
    assert style(
        "Hello",
        fg="cyan",
        bg="black",
        reverse=True,
        reset=False,
    ) == "\x1b[36m\x1b[40m\x1b[7mHello"


def test_style_preserves_unicode_text():
    assert style("こんにちは 🌍", bold=True) == "\x1b[1mこんにちは 🌍\x1b[0m"




def test_style_preserves_existing_ansi_sequences_in_text():
    text = "\x1b[31mAlready red\x1b[0m"
    assert style(text, bold=True) == f"\x1b[1m{text}\x1b[0m"


@pytest.mark.parametrize(
    "color",
    [
        "purple",
        
        
        
        
        
        
    ],
)
def test_style_invalid_foreground_color_raises_value_error(color):
    with pytest.raises(ValueError):
        style("X", fg=color)


@pytest.mark.parametrize(
    "color",
    [
        "purple",
        
        
        
        
        
        
    ],
)
def test_style_invalid_background_color_raises_value_error(color):
    with pytest.raises(ValueError):
        style("X", bg=color)


@pytest.mark.parametrize("color", [-1, 256, ])
def test_style_out_of_range_foreground_integer_raises_value_error(color):
    with pytest.raises(ValueError):
        style("X", fg=color)


@pytest.mark.parametrize("color", [-1, 256, ])
def test_style_out_of_range_background_integer_raises_value_error(color):
    with pytest.raises(ValueError):
        style("X", bg=color)


@pytest.mark.parametrize(
    "color",
    [
        (),
        (0, 0),
        (0, 0, 0, 0),
        (-1, 0, 0),
        (0, 256, 0),
        
        (1, 2, "3"),
        (1.0, 2, 3),
        ("1", "2", "3"),
    ],
)
def test_style_invalid_foreground_rgb_raises_value_error(color):
    with pytest.raises(ValueError):
        style("X", fg=color)


@pytest.mark.parametrize(
    "color",
    [
        (),
        (0, 0),
        (0, 0, 0, 0),
        (-1, 0, 0),
        (0, 256, 0),
        
        (1, 2, "3"),
        (1.0, 2, 3),
        ("1", "2", "3"),
    ],
)
def test_style_invalid_background_rgb_raises_value_error(color):
    with pytest.raises(ValueError):
        style("X", bg=color)


@pytest.mark.parametrize(
    "color",
    [
        1.5,
        True,
        
        object(),
        ["red"],
        {"color": "red"},
    ],
)
def test_style_invalid_foreground_types_raise_value_error(color):
    with pytest.raises(ValueError):
        style("X", fg=color)


@pytest.mark.parametrize(
    "color",
    [
        1.5,
        True,
        
        object(),
        ["blue"],
        {"color": "blue"},
    ],
)
def test_style_invalid_background_types_raise_value_error(color):
    with pytest.raises(ValueError):
        style("X", bg=color)
