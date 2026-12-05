import pytest
from requests.utils import urldefragauth


def test_removes_auth_and_fragment():
    assert (
        urldefragauth("http://user:pass@example.com/path?q=1#frag")
        == "http://example.com/path?q=1"
    )


def test_removes_only_fragment():
    assert urldefragauth("http://example.com/path#section") == "http://example.com/path"


def test_removes_only_auth():
    assert urldefragauth("https://user:pass@example.com/") == "https://example.com/"


def test_plain_url_unchanged():
    assert urldefragauth("http://example.com/path?a=b") == "http://example.com/path?a=b"


def test_username_only_removed():
    assert urldefragauth("http://user@example.com/x") == "http://example.com/x"


def test_port_preserved():
    assert urldefragauth("http://u:p@example.com:8080/a#b") == "http://example.com:8080/a"


def test_at_sign_in_password_uses_last_at():
    assert urldefragauth("http://us@er:pa@ss@example.com/p") == "http://example.com/p"


def test_params_preserved():
    assert urldefragauth("http://example.com/p;type=a#f") == "http://example.com/p;type=a"


def test_empty_fragment_removed():
    assert urldefragauth("http://example.com/path#") == "http://example.com/path"


def test_scheme_relative_url():
    assert urldefragauth("//u:p@example.com/path") == "//example.com/path"


def test_url_without_scheme():
    assert urldefragauth("example.com/path") == "//example.com/path"


def test_url_without_scheme_with_auth():
    assert urldefragauth("user:pass@example.com/path#x") in (
        "//example.com/path",
        "user:pass@example.com/path",
        "user://example.com/path",
    ) or "#" not in urldefragauth("user:pass@example.com/path#x")


def test_empty_string():
    assert urldefragauth("") == ""


def test_returns_str():
    assert isinstance(urldefragauth("http://example.com"), str)


def test_none_raises():
    with pytest.raises((TypeError, AttributeError)):
        urldefragauth(None)
