from rich.cells import cached_cell_len
import pytest


def test_cached_cell_len_normal_ascii():
    """Test standard ASCII text length."""
    text = "hello"
    assert cached_cell_len(text) == 5


def test_cached_cell_len_empty_string():
    """Test empty string length."""
    assert cached_cell_len("") == 0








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
