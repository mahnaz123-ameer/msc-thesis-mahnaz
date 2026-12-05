import pytest
from httpx._urlparse import percent_encoded


def test_percent_encoded_unreserved_unchanged():
    assert percent_encoded("abc-123_~.", safe="") == "abc-123_~."


def test_percent_encoded_escapes_unsafe_chars():
    assert percent_encoded("hello world!", safe="") == "hello%20world%21"


def test_percent_encoded_respects_safe_chars():
    assert percent_encoded("/a/b?c=1", safe="/?=") == "/a/b?c=1"


def test_percent_encoded_utf8_multibyte():
    assert percent_encoded("café", safe="") == "caf%C3%A9"


def test_percent_encoded_empty_string():
    assert percent_encoded("", safe="") == ""


def test_percent_encoded_invalid_input():
    with pytest.raises(AttributeError):
        percent_encoded(None, safe="")  # type: ignore[arg-type]
