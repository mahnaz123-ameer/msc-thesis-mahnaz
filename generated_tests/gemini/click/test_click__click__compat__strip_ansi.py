import pytest
from click._compat import strip_ansi


def test_strip_ansi_normal_text():
    """Test that normal text without ANSI escape sequences remains unchanged."""
    text = "Hello, World!"
    assert strip_ansi(text) == "Hello, World!"


def test_strip_ansi_simple_color():
    """Test removing simple ANSI color codes."""
    # Red text: \033[31mHello\033[0m
    text = "\033[31mHello\033[0m"
    assert strip_ansi(text) == "Hello"


def test_strip_ansi_complex_styles():
    """Test removing multiple ANSI styling codes (bold, underline, colors)."""
    # Bold, underline, and color combined
    text = "\033[1m\033[4m\033[32mSuccess\033[0m"
    assert strip_ansi(text) == "Success"


def test_strip_ansi_mixed_content():
    """Test text containing both ANSI codes and plain text."""
    text = "Status: \033[32m[OK]\033[0m and \033[31m[ERROR]\033[0m"
    assert strip_ansi(text) == "Status: [OK] and [ERROR]"


def test_strip_ansi_empty_string():
    """Test that an empty string returns an empty string."""
    assert strip_ansi("") == ""


def test_strip_ansi_no_ansi_present():
    """Test a string with special characters that are not ANSI sequences."""
    text = "12345!@#$%^&*()_+-=[]{}|;':\",./<>?"
    assert strip_ansi(text) == text


def test_strip_ansi_invalid_input_type():
    """Test that passing non-string inputs raises a TypeError."""
    with pytest.raises(TypeError):
        strip_ansi(None)  # type: ignore

    with pytest.raises(TypeError):
        strip_ansi(123)  # type: ignore
