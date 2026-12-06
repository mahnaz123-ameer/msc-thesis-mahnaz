import pytest
from requests.utils import prepend_scheme_if_needed












def test_auth_preserved():
    assert (
        prepend_scheme_if_needed("user:pass@example.com", "http")
        == "http://user:pass@example.com"
    )


def test_auth_preserved_with_existing_scheme():
    assert (
        prepend_scheme_if_needed("http://user:pass@example.com:3128", "https")
        == "http://user:pass@example.com:3128"
    )






def test_existing_scheme_with_path_unchanged():
    url = "http://example.com/a/b?x=y"
    assert prepend_scheme_if_needed(url, "https") == url


def test_returns_str():
    assert isinstance(prepend_scheme_if_needed("example.com", "http"), str)


def test_non_string_raises():
    with pytest.raises(Exception):
        prepend_scheme_if_needed(12345, "http")
