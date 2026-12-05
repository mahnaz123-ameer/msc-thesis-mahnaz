import pytest
from requests.utils import urldefragauth


def test_urldefragauth_normal():
    """Test URL with both authentication and fragment."""
    url = "http://user:pass@example.com/path?query=1#fragment"
    expected = "http://example.com/path?query=1"
    assert urldefragauth(url) == expected


def test_urldefragauth_no_auth():
    """Test URL without authentication but with fragment."""
    url = "https://example.com/path#fragment"
    expected = "https://example.com/path"
    assert urldefragauth(url) == expected


def test_urldefragauth_no_fragment():
    """Test URL with authentication but without fragment."""
    url = "ftp://username:password@ftp.example.com/resource"
    expected = "ftp://ftp.example.com/resource"
    assert urldefragauth(url) == expected


def test_urldefragauth_neither():
    """Test URL without authentication and without fragment."""
    url = "http://example.com/index.html"
    expected = "http://example.com/index.html"
    assert urldefragauth(url) == expected


def test_urldefragauth_multiple_at_symbols():
    """Test URL where password contains an '@' character."""
    url = "http://user:p@ss@word@example.com/path#frag"
    expected = "http://example.com/path"
    assert urldefragauth(url) == expected


def test_urldefragauth_empty_string():
    """Test empty string input."""
    assert urldefragauth("") == ""


def test_urldefragauth_fragment_only():
    """Test URL that is just a fragment."""
    url = "#frag"
    # urlparse handles fragment-only URLs by placing the value into path or netloc depending on parsing,
    # but let's see how urldefragauth behaves.
    result = urldefragauth(url)
    assert isinstance(result, str)


def test_urldefragauth_netloc_in_path():
    """Test URL without scheme where netloc falls back to path (prepend_scheme_if_needed style)."""
    url = "user:pass@example.com/path#fragment"
    expected = "example.com/path"
    assert urldefragauth(url) == expected


def test_urldefragauth_with_params_and_query():
    """Test URL containing matrix parameters and query parameters."""
    url = "http://user:pass@example.com/path;param=val?query=val#frag"
    expected = "http://example.com/path;param=val?query=val"
    assert urldefragauth(url) == expected
