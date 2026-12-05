import pytest

import httpx
from httpx._urlparse import validate_path


@pytest.mark.parametrize("has_scheme", [True, False])
def test_authority_empty_path_ok(has_scheme):
    assert validate_path("", has_scheme=has_scheme, has_authority=True) is None


def test_authority_slash_path_ok():
    validate_path("/a/b", has_scheme=True, has_authority=True)


def test_authority_double_slash_path_ok():
    validate_path("//a", has_scheme=True, has_authority=True)


def test_authority_path_without_slash_raises():
    with pytest.raises(httpx.InvalidURL, match="must be empty or begin with '/'"):
        validate_path("a/b", has_scheme=True, has_authority=True)


def test_authority_without_scheme_path_without_slash_raises():
    with pytest.raises(httpx.InvalidURL):
        validate_path("abc", has_scheme=False, has_authority=True)


def test_relative_normal_path_ok():
    validate_path("a/b", has_scheme=False, has_authority=False)
    validate_path("/a/b", has_scheme=False, has_authority=False)


def test_relative_empty_path_ok():
    validate_path("", has_scheme=False, has_authority=False)


def test_relative_double_slash_raises():
    with pytest.raises(httpx.InvalidURL, match="starting with '//'"):
        validate_path("//a", has_scheme=False, has_authority=False)


def test_relative_colon_raises():
    with pytest.raises(httpx.InvalidURL, match="starting with ':'"):
        validate_path(":a", has_scheme=False, has_authority=False)


def test_relative_colon_later_ok():
    validate_path("a:b", has_scheme=False, has_authority=False)


def test_scheme_without_authority_allows_double_slash():
    validate_path("//a", has_scheme=True, has_authority=False)


def test_scheme_without_authority_allows_colon():
    validate_path(":a", has_scheme=True, has_authority=False)


def test_scheme_without_authority_allows_relative():
    validate_path("a/b", has_scheme=True, has_authority=False)


def test_invalid_url_is_value_error_subclass_or_exception():
    with pytest.raises(Exception):
        validate_path("x", has_scheme=False, has_authority=True)


def test_none_path_raises_type_error():
    with pytest.raises((TypeError, AttributeError)):
        validate_path(None, has_scheme=False, has_authority=False)
