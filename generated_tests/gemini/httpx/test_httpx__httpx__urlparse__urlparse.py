import pytest
from httpx import InvalidURL
from httpx._urlparse import urlparse


def test_urlparse_full_url():
    res = urlparse("https://user:pass@Example.COM:8443/a/../b?x=1#frag")
    assert res.scheme == "https"
    assert res.userinfo == "user:pass"
    assert res.host == "example.com"
    assert res.port == 8443
    assert res.path == "/b"
    assert res.query == "x=1"
    assert res.fragment == "frag"


def test_urlparse_relative_url():
    res = urlparse("/items?page=2")
    assert res.scheme == ""
    assert res.host == ""
    assert res.port is None
    assert res.path == "/items"
    assert res.query == "page=2"
    assert res.fragment is None


def test_urlparse_component_overrides():
    res = urlparse("https://example.com/old", path="/new", query="q=1")
    assert res.path == "/new"
    assert res.query == "q=1"


def test_urlparse_invalid_control_char_raises():
    with pytest.raises(InvalidURL, match="non-printable ASCII"):
        urlparse("https://example.com/bad\npath")


def test_urlparse_too_long_raises():
    with pytest.raises(InvalidURL, match="too long"):
        urlparse("https://example.com/" + "a" * 70000)


def test_urlparse_invalid_scheme_override_raises():
    with pytest.raises(InvalidURL, match="Invalid URL component"):
        urlparse("https://example.com", scheme="123bad")
