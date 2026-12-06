import pytest
from requests.utils import requote_uri


def test_simple_uri_unchanged():
    uri = "http://example.com/path?a=1&b=2"
    assert requote_uri(uri) == uri






def test_idempotent():
    once = requote_uri("http://example.com/some path/ü?q=a b")
    assert requote_uri(once) == once












def test_invalid_percent_escape_is_quoted():
    assert (
        requote_uri("http://example.com/fiz?buz=%ppicture")
        == "http://example.com/fiz?buz=%25ppicture"
    )






def test_returns_str():
    assert isinstance(requote_uri("http://example.com"), str)


def test_none_raises():
    with pytest.raises((TypeError, AttributeError)):
        requote_uri(None)
