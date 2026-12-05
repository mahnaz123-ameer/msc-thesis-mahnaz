import pytest
from requests.utils import prepend_scheme_if_needed


def test_prepend_scheme_if_needed_no_scheme():
    assert prepend_scheme_if_needed("example.com/path?a=1#f", "https") == "https://example.com/path?a=1#f"
    assert prepend_scheme_if_needed("example.com:8080/api", "http") == "http://example.com:8080/api"


def test_prepend_scheme_if_needed_existing_scheme_preserved():
    assert prepend_scheme_if_needed("http://example.com/path", "https") == "http://example.com/path"


def test_prepend_scheme_if_needed_with_auth():
    assert prepend_scheme_if_needed("//user:pass@example.com/test", "https") == "https://user:pass@example.com/test"


def test_prepend_scheme_if_needed_empty_or_none_url():
    assert prepend_scheme_if_needed("", "https") == "https://"
    assert prepend_scheme_if_needed(None, "https") == "https://"


def test_prepend_scheme_if_needed_invalid_type():
    with pytest.raises(TypeError):
        prepend_scheme_if_needed(123, "https")
