from rich.cells import cached_cell_len
import pytest


def test_cached_cell_len_normal_ascii():
    """Test standard ASCII text length."""
    text = "hello"
    assert cached_cell_len(text) == 5


def test_cached_cell_len_empty_string():
    """Test empty string length."""
    assert cached_cell_len("") == 0


def test_cached_cell_len_wide_characters():
    """Test text containing wide characters (e.g., CJK characters)."""
    # Each of these Chinese characters typically takes 2 cells.
    text = "你好"
    assert cached_cell_len(text) == 4


def test_cached_cell_len_mixed_characters():
    """Test mixture of ASCII and wide characters."""
    text = "a你b好c"
    # a (1) + 你 (2) + b (1) + 好 (2) + c (1) = 7
    assert cached_cell_len(text) == 7


def test_cached_cell_len_zero_width_and_control():
    """Test text with zero-width characters or control characters."""
    # Zero-width space or similar characters might have 0 width.
    text = "a\u200b b"  # 'a', zero-width space, ' ', 'b'
    # 'a' (1), '\u200b' (0), ' ' (1), 'b' (1) -> total 3
    assert cached_cell_len(text) == 3


def test_cached_cell_len_unicode_versions():
    """Test with different explicit unicode_version arguments."""
    text = "world"
    assert cached_cell_len(text, unicode_version="auto") == 5
    assert cached_cell_len(text, unicode_version="latest") == 5


def test_cached_cell_len_caching_behavior():
    """Verify that results are consistent across multiple calls (leveraging the lru_cache)."""
    text = "cache_test"
    assert cached_cell_len(text) == 10
    # Call again to hit the cache path
    assert cached_cell_len(text) == 10


def test_cached_cell_len_invalid_inputs():
    """Test behavior with invalid input types or arguments if applicable."""
    # Passing a non-string should raise a TypeError (either from _cell_len or internal handling)
    with pytest.raises((TypeError, AttributeError)):
        cached_cell_len(None)  # type: ignore

    with pytest.raises((TypeError, AttributeError)):
        cached_cell_len(12345)  # type: ignore
