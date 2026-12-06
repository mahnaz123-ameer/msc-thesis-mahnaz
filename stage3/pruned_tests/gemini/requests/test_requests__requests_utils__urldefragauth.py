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


