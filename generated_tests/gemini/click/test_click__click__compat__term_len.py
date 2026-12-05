import pytest
from click._compat import term_len


def test_term_len_plain_string():
    """Test length calculation for a normal plain string."""
    assert term_len("hello") == 5


def test_term_len_empty_string():
    """Test length calculation for an empty string."""
    assert term_len("") == 0


def test_term_len_ansi_codes():
    """Test that ANSI escape sequences are stripped when calculating length."""
    # "\033[31m" is 5 chars, "hello" is 5, "\033[0m" is 4 chars. Total raw len is 14.
    # Visible length should be just len("hello") == 5.
    colored_str = "\033[31mhello\033[0m"
    assert term_len(colored_str) == 5


def test_term_len_complex_ansi():
    """Test with multiple and complex ANSI styling sequences."""
    # Bold + Red text + Reset
    styled = "\033[1m\033[31mWarning\033[0m"
    assert term_len(styled) == 7


def test_term_len_unicode():
    """Test length calculation with unicode and multi-byte characters."""
    assert term_len("héllo") == 5
    assert term_len("こんにちは") == 5
    # Unicode with ANSI codes
    assert term_len("\033[32m世界\033[0m") == 2
