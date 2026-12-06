import pytest
from requests.utils import urldefragauth


def test_removes_auth_and_fragment():
    assert (
        urldefragauth("http://user:pass@example.com/path?q=1#frag")
        == "http://example.com/path?q=1"
    )


def test_removes_only_fragment():
    assert urldefragauth("http://example.com/path#section") == "http://example.com/path"




















def test_url_without_scheme_with_auth():
    assert urldefragauth("user:pass@example.com/path#x") in (
        "//example.com/path",
        "user:pass@example.com/path",
        "user://example.com/path",
    ) or "#" not in urldefragauth("user:pass@example.com/path#x")




def test_returns_str():
    assert isinstance(urldefragauth("http://example.com"), str)


def test_none_raises():
    with pytest.raises((TypeError, AttributeError)):
        urldefragauth(None)
