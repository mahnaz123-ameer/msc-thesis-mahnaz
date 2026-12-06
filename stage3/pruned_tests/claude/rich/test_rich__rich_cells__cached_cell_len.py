import pytest

from rich.cells import cached_cell_len


def test_ascii_text():
    assert cached_cell_len("hello") == 5














def test_latest_unicode_version():
    assert cached_cell_len("hello", "latest") == 5


def test_result_is_int():
    assert isinstance(cached_cell_len("abc"), int)


def test_result_is_cached():
    cached_cell_len.cache_clear()
    cached_cell_len("cache me")
    before = cached_cell_len.cache_info().hits
    cached_cell_len("cache me")
    assert cached_cell_len.cache_info().hits == before + 1


def test_unhashable_argument_raises_type_error():
    with pytest.raises(TypeError):
        cached_cell_len(["a", "b"])


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        cached_cell_len(None)
