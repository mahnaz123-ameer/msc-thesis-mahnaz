from rich.cells import cell_len
import pytest


def test_cell_len_normal_ascii():
    """Test cell length of basic ASCII strings."""
    assert cell_len("hello") == 5
    assert cell_len("world 123") == 9
    assert cell_len("") == 0


def test_cell_len_wide_characters():
    """Test cell length with full-width / wide Unicode characters (e.g., CJK)."""
    # Each of these Chinese characters typically takes 2 cells.
    assert cell_len("你好") == 4
    assert cell_len("a你b") == 4


def test_cell_len_zero_width():
    """Test cell length with zero-width characters and combining marks."""
    # Combining acute accent (U+0301) usually has 0 cell width.
    # 'e' (1) + combining acute (0) = 1
    text = "e\u0301"
    assert cell_len(text) == 1


def test_cell_len_long_string():
    """Test the code path for strings of length >= 512."""
    # Create an ASCII string longer than 512 characters
    long_ascii = "a" * 600
    assert cell_len(long_ascii) == 600

    # Create a wide character string longer than 512 characters
    long_wide = "你" * 300  # 300 * 2 = 600 cells, string len is 300 (< 512, wait)
    # Let's make the string length >= 512 by repeating a wide char 300 times (len is 300, which is < 512).
    # To test _cell_len directly via length of text >= 512:
    long_wide_chars = "你" * 300
    # Wait, len("你" * 300) is 300, which is < 512.
    # To get len(text) >= 512, we need 512+ characters.
    long_wide_text = "你" * 600
    assert len(long_wide_text) == 600
    assert cell_len(long_wide_text) == 1200


def test_cell_len_unicode_versions():
    """Test passing different unicode_version arguments."""
    assert cell_len("hello", unicode_version="auto") == 5
    assert cell_len("hello", unicode_version="latest") == 5
    assert cell_len("你好", unicode_version="11.0") == 4


def test_cell_len_invalid_inputs():
    """Test behavior with invalid input types or arguments."""
    # Passing a non-string should raise a TypeError (since len() or internal processing expects str)
    with pytest.raises(TypeError):
        cell_len(None)  # type: ignore

    with pytest.raises(TypeError):
        cell_len(123)  # type: ignore
