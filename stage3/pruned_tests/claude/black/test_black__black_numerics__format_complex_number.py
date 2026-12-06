import pytest

from black.numerics import format_complex_number


def test_integer_complex_unchanged():
    assert format_complex_number("10j") == "10j"
















def test_only_suffix():
    # number part is empty string
    result = format_complex_number("j")
    assert result.endswith("j")


def test_empty_string_raises_index_error():
    with pytest.raises(IndexError):
        format_complex_number("")


def test_non_string_raises():
    with pytest.raises(TypeError):
        format_complex_number(10)
