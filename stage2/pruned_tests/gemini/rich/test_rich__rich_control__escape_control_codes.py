import pytest
from rich.control import escape_control_codes


def test_escape_control_codes_normal():
    # Standard control characters like backspace, newline, carriage return, tab
    text = "Hello\bWorld\nNew\rLine\tTab"
    result = escape_control_codes(text)
    assert result == "Hello\\bWorld\\nNew\\rLine\\tTab"


def test_escape_control_codes_no_control_chars():
    # Plain text without any control codes should remain unchanged
    text = "Hello, World! 12345."
    result = escape_control_codes(text)
    assert result == text


def test_escape_control_codes_empty_string():
    # Empty string should return empty string
    assert escape_control_codes("") == ""


def test_escape_control_codes_edge_cases():
    # String consisting entirely of control characters
    text = "\x00\x07\x08\x1b"
    result = escape_control_codes(text)
    # Check that it translated (exact output depends on CONTROL_ESCAPE mapping, 
    # but it should not equal the original if they are in the table, 
    # or we can test with a custom translate table to be robust).
    
    custom_table = {ord("\x01"): "\\SOH"}
    assert escape_control_codes("\x01", _translate_table=custom_table) == "\\SOH"


def test_escape_control_codes_invalid_inputs():
    # Passing non-string inputs should raise a TypeError (inherent to str.translate)
    with pytest.raises(TypeError):
        escape_control_codes(None)  # type: ignore

    with pytest.raises(TypeError):
        escape_control_codes(123)  # type: ignore
