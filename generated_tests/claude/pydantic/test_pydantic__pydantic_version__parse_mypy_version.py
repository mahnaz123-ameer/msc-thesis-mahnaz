import pytest

from pydantic.version import parse_mypy_version


def test_normal_version():
    assert parse_mypy_version("1.11.0") == (1, 11, 0)


def test_returns_tuple_of_ints():
    result = parse_mypy_version("0.910.1")
    assert isinstance(result, tuple)
    assert all(isinstance(part, int) for part in result)


def test_version_with_dev_suffix():
    assert parse_mypy_version("1.11.0+dev.d6d9d8cd4f27c52edac1f537e236ec48a01e54cb.dirty") == (1, 11, 0)


def test_version_with_simple_plus_suffix():
    assert parse_mypy_version("0.982+local") == (0, 982)


def test_two_part_version():
    assert parse_mypy_version("0.800") == (0, 800)


def test_leading_zeros_are_parsed():
    assert parse_mypy_version("01.02.03") == (1, 2, 3)


def test_single_number():
    assert parse_mypy_version("2") == (2,)


def test_empty_string_raises_value_error():
    with pytest.raises(ValueError):
        parse_mypy_version("")


def test_non_numeric_part_raises_value_error():
    with pytest.raises(ValueError):
        parse_mypy_version("1.11.0rc1")


def test_dash_suffix_raises_value_error():
    with pytest.raises(ValueError):
        parse_mypy_version("1.0.0-dev")


def test_trailing_dot_raises_value_error():
    with pytest.raises(ValueError):
        parse_mypy_version("1.2.")


def test_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        parse_mypy_version(None)
