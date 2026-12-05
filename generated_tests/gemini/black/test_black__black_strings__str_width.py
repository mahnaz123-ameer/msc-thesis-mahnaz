import pytest
from black.strings import str_width


def test_str_width_ascii_normal():
    # Normal ASCII string
    assert str_width("hello") == 5


def test_str_width_ascii_empty():
    # Empty string edge case
    assert str_width("") == 0


def test_str_width_ascii_whitespace():
    # ASCII string with spaces and symbols
    assert str_width("hello world! 123") == 16


def test_str_width_non_ascii_unicode():
    # Non-ASCII characters (e.g., emojis or accented characters)
    # Most standard accents have width 1, emojis often have width 2
    assert str_width("café") == 4


def test_str_width_east_asian_wide():
    # CJK characters typically have an East Asian Width of 'W' or 'F' (width 2)
    # "你好" consists of two Chinese characters, each taking width 2.
    assert str_width("你好") == 4


def test_str_width_mixed():
    # Mix of ASCII, standard unicode, and wide East Asian characters
    # "a" (1) + "中" (2) + "b" (1) + "文" (2) = 6
    assert str_width("a中文b") == 6


def test_str_width_invalid_inputs():
    # Type checking / invalid inputs: str_width expects a str.
    # Passing non-string inputs should raise a TypeError.
    with pytest.raises(TypeError):
        str_width(None)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        str_width(123)  # type: ignore[arg-type]
