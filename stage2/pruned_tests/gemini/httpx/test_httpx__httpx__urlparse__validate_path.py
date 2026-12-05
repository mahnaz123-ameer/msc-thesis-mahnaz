import pytest
from httpx import InvalidURL
from httpx._urlparse import validate_path


def test_validate_path_valid_cases():
    validate_path("", has_scheme=True, has_authority=True)
    validate_path("/index.html", has_scheme=True, has_authority=True)
    validate_path("relative/path", has_scheme=False, has_authority=False)
    validate_path("a:b", has_scheme=False, has_authority=False)


def test_validate_path_with_authority_must_start_with_slash():
    with pytest.raises(InvalidURL, match="begin with '/'"):
        validate_path("no-slash", has_scheme=True, has_authority=True)


def test_validate_path_relative_cannot_start_with_double_slash():
    with pytest.raises(InvalidURL, match="starting with '//'"):
        validate_path("//evil.com/path", has_scheme=False, has_authority=False)


def test_validate_path_relative_cannot_start_with_colon():
    with pytest.raises(InvalidURL, match="starting with ':'"):
        validate_path(":8080/path", has_scheme=False, has_authority=False)
