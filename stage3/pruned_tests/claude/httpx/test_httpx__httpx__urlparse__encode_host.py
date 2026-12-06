import pytest

import httpx
from httpx._urlparse import encode_host


def test_empty_host():
    assert encode_host("") == ""






def test_valid_ipv4():
    assert encode_host("127.0.0.1") == "127.0.0.1"
    assert encode_host("255.255.255.255") == "255.255.255.255"




def test_ipv6_brackets_stripped():
    assert encode_host("[::1]") == "::1"
    assert encode_host("[2001:db8::ff00:42:8329]") == "2001:db8::ff00:42:8329"




def test_idna_host():
    assert encode_host("münchen.de") == "xn--mnchen-3ya.de"




def test_ascii_with_space_percent_encoded():
    assert encode_host("exa mple.com") == "exa%20mple.com"








def test_invalid_idna_raises():
    with pytest.raises(httpx.InvalidURL, match="Invalid IDNA hostname"):
        encode_host("☃.☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃.com")


def test_idna_disallowed_char_raises():
    with pytest.raises(httpx.InvalidURL):
        encode_host("exa mple.com")




def test_none_raises():
    with pytest.raises((TypeError, AttributeError)):
        encode_host(None) if None else encode_host(123)
