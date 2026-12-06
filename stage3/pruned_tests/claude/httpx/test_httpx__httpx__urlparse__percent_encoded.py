import pytest
from httpx._urlparse import percent_encoded


def test_empty_string():
    assert percent_encoded("", safe="") == ""


def test_unreserved_unchanged():
    s = "ABCxyz0129-._~"
    assert percent_encoded(s, safe="") == s


def test_space_encoded():
    assert percent_encoded("a b", safe="") == "a%20b"




























def test_none_string_raises():
    with pytest.raises((TypeError, AttributeError)):
        percent_encoded(None, safe="")


def test_none_safe_raises():
    with pytest.raises(TypeError):
        percent_encoded("a b", safe=None)
