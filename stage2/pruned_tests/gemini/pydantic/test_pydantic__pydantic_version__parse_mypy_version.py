import pytest
from pydantic.version import parse_mypy_version


def test_parse_mypy_version_normal() -> None:
    assert parse_mypy_version("1.11.0") == (1, 11, 0)
    assert parse_mypy_version("0.991.0") == (0, 991, 0)
    assert parse_mypy_version("2.0.1") == (2, 0, 1)


def test_parse_mypy_version_with_plus() -> None:
    assert parse_mypy_version("1.11.0+dev.d6d9d8cd") == (1, 11, 0)
    assert parse_mypy_version("1.8.0+dirty") == (1, 8, 0)


def test_parse_mypy_version_two_parts() -> None:
    # Edge case: version string with only two components
    assert parse_mypy_version("1.11") == (1, 11)  # type: ignore[comparison-overlap]


def test_parse_mypy_version_invalid_non_numeric() -> None:
    with pytest.raises(ValueError):
        parse_mypy_version("1.11.x")


def test_parse_mypy_version_invalid_empty() -> None:
    with pytest.raises(ValueError):
        parse_mypy_version("")
