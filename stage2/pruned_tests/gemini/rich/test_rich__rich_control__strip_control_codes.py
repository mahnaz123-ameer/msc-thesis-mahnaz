import pytest
from rich.control import strip_control_codes


def test_strip_control_codes_normal():
    """Test removing typical ANSI escape/control codes from a string."""
    # Standard SGR (Select Graphic Rendition) ANSI escape sequence embedded in text
    text = "Hello \x1b[31mWorld\x1b[0m!"
    assert strip_control_codes(text) == "Hello World!"


def test_strip_control_codes_no_codes():
    """Test a plain string without any control codes."""
    text = "Just plain text 123."
    assert strip_control_codes(text) == "Just plain text 123."


def test_strip_control_codes_empty():
    """Test an empty string input."""
    assert strip_control_codes("") == ""


def test_strip_control_codes_only_codes():
    """Test a string consisting solely of control codes."""
    text = "\x1b[31m\x1b[0m\x07"
    assert strip_control_codes(text) == ""


def test_strip_control_codes_various_ascii_controls():
    """Test stripping various ASCII control characters (like bell, backspace, etc.)."""
    # \x07 (bell), \x08 (backspace), \x1b (escape)
    text = "A\x07B\x08C\x1bD"
    result = strip_control_codes(text)
    # Depending on the exact translation table, typical C0 control codes are stripped.
    # Let's verify that the control codes are removed.
    assert "\x07" not in result
    assert "\x08" not in result
    assert "\x1b" not in result


def test_strip_control_codes_custom_translate_table():
    """Test passing a custom translation table."""
    # Remove digits using str.maketrans
    custom_table = str.maketrans("", "", "0123456789")
    text = "Room 404: Not Found"
    assert strip_control_codes(text, _translate_table=custom_table) == "Room : Not Found"


def test_strip_control_codes_invalid_inputs():
    """Test edge cases with invalid types where str methods would fail or raise TypeError."""
    with pytest.raises(TypeError):
        # Passing an integer instead of a string should raise a TypeError in .translate()
        strip_control_codes(123)  # type: ignore

    with pytest.raises(TypeError):
        # Passing None instead of a string should raise a TypeError
        strip_control_codes(None)  # type: ignore
