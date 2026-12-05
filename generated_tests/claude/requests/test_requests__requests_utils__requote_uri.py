import pytest
from requests.utils import requote_uri


def test_simple_uri_unchanged():
    uri = "http://example.com/path?a=1&b=2"
    assert requote_uri(uri) == uri


def test_space_is_quoted():
    assert requote_uri("http://example.com/a b") == "http://example.com/a%20b"


def test_already_quoted_not_double_quoted():
    uri = "http://example.com/a%20b"
    assert requote_uri(uri) == uri


def test_idempotent():
    once = requote_uri("http://example.com/some path/ü?q=a b")
    assert requote_uri(once) == once


def test_unreserved_percent_escape_is_unquoted():
    assert requote_uri("http://example.com/%7Euser") == "http://example.com/~user"


def test_unreserved_letter_escape_is_unquoted():
    assert requote_uri("http://example.com/%41") == "http://example.com/A"


def test_reserved_percent_escape_preserved():
    uri = "http://example.com/a%2Fb"
    assert requote_uri(uri) == uri


def test_reserved_characters_not_quoted():
    uri = "http://user:pass@example.com:8080/p;x?a=1&b=[2]#frag!$'()*+,"
    assert requote_uri(uri) == uri


def test_non_ascii_is_utf8_quoted():
    assert requote_uri("http://example.com/ü") == "http://example.com/%C3%BC"


def test_invalid_percent_escape_is_quoted():
    assert (
        requote_uri("http://example.com/fiz?buz=%ppicture")
        == "http://example.com/fiz?buz=%25ppicture"
    )


def test_trailing_percent_quoted_when_invalid():
    assert requote_uri("http://example.com/%zz") == "http://example.com/%25zz"


def test_empty_string():
    assert requote_uri("") == ""


def test_returns_str():
    assert isinstance(requote_uri("http://example.com"), str)


def test_none_raises():
    with pytest.raises((TypeError, AttributeError)):
        requote_uri(None)
