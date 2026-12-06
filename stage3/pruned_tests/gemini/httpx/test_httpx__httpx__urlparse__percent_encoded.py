import pytest
from httpx._urlparse import percent_encoded


def test_percent_encoded_unreserved_unchanged():
    assert percent_encoded("abc-123_~.", safe="") == "abc-123_~."


def test_percent_encoded_escapes_unsafe_chars():
    assert percent_encoded("hello world!", safe="") == "hello%20world%21"








def test_percent_encoded_invalid_input():
    with pytest.raises(AttributeError):
        percent_encoded(None, safe="")  # type: ignore[arg-type]
