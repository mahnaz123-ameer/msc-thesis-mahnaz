import pytest
from click.termui import unstyle


def test_unstyle_plain_text():
    """Test that plain text remains completely unchanged."""
    text = "Hello, World!"
    assert unstyle(text) == "Hello, World!"


def test_unstyle_with_ansi_codes():
    """Test that standard ANSI escape sequences are removed."""
    # Red text: \033[31mHello\033[0m
    styled = "\033[31mHello\033[0m World"
    assert unstyle(styled) == "Hello World"


def test_unstyle_complex_ansi_codes():
    """Test with multiple styles, colors, and bold/underline codes."""
    # Bold, Red, Underline
    styled = "\033[1m\033[31m\033[4mWarning!\033[0m"
    assert unstyle(styled) == "Warning!"


def test_unstyle_empty_string():
    """Test handling of an empty string."""
    assert unstyle("") == ""


def test_unstyle_only_ansi_codes():
    """Test a string consisting only of ANSI codes."""
    styled = "\033[31m\033[0m"
    assert unstyle(styled) == ""


def test_unstyle_non_string_input():
    """Test that passing non-string inputs raises an appropriate TypeError."""
    with pytest.raises(TypeError):
        unstyle(None)  # type: ignore

    with pytest.raises(TypeError):
        unstyle(123)  # type: ignore
