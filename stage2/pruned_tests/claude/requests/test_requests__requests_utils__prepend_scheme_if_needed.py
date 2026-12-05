import pytest
from requests.utils import prepend_scheme_if_needed


def test_adds_scheme_to_bare_host():
    assert prepend_scheme_if_needed("example.com", "http") == "http://example.com"


def test_does_not_replace_existing_scheme():
    assert prepend_scheme_if_needed("https://example.com", "http") == "https://example.com"


def test_host_with_port():
    assert prepend_scheme_if_needed("example.com:8080", "http") == "http://example.com:8080"


def test_host_with_path():
    assert prepend_scheme_if_needed("example.com/path", "http") == "http://example.com/path"


def test_query_and_fragment_preserved():
    assert (
        prepend_scheme_if_needed("example.com/path?q=1#frag", "https")
        == "https://example.com/path?q=1#frag"
    )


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


def test_ip_address():
    assert prepend_scheme_if_needed("10.0.0.1:3128", "http") == "http://10.0.0.1:3128"


def test_socks_scheme():
    assert prepend_scheme_if_needed("proxy.local:1080", "socks5") == "socks5://proxy.local:1080"


def test_existing_scheme_with_path_unchanged():
    url = "http://example.com/a/b?x=y"
    assert prepend_scheme_if_needed(url, "https") == url


def test_returns_str():
    assert isinstance(prepend_scheme_if_needed("example.com", "http"), str)


def test_non_string_raises():
    with pytest.raises(Exception):
        prepend_scheme_if_needed(12345, "http")
