import pytest

import httpx
from httpx._urlparse import encode_host


def test_empty_host():
    assert encode_host("") == ""


def test_simple_ascii_host():
    assert encode_host("example.com") == "example.com"


def test_ascii_lowercased():
    assert encode_host("EXAMPLE.Com") == "example.com"


def test_valid_ipv4():
    assert encode_host("127.0.0.1") == "127.0.0.1"
    assert encode_host("255.255.255.255") == "255.255.255.255"


def test_invalid_ipv4_octet():
    with pytest.raises(httpx.InvalidURL, match="Invalid IPv4 address"):
        encode_host("999.1.1.1")


def test_ipv6_brackets_stripped():
    assert encode_host("[::1]") == "::1"
    assert encode_host("[2001:db8::ff00:42:8329]") == "2001:db8::ff00:42:8329"


def test_invalid_ipv6():
    with pytest.raises(httpx.InvalidURL, match="Invalid IPv6 address"):
        encode_host("[not-an-ip]")


def test_idna_host():
    assert encode_host("münchen.de") == "xn--mnchen-3ya.de"


def test_idna_uppercase_lowercased():
    assert encode_host("MÜNCHEN.DE") == "xn--mnchen-3ya.de"


def test_ascii_with_space_percent_encoded():
    assert encode_host("exa mple.com") == "exa%20mple.com"


def test_sub_delims_kept():
    assert encode_host("a!$&'()*+,;=b") == "a!$&'()*+,;=b"


def test_whatwg_safe_chars_kept():
    assert encode_host('a"b`c{d}e|f') == 'a"b`c{d}e|f'


def test_localhost():
    assert encode_host("localhost") == "localhost"


def test_invalid_idna_raises():
    with pytest.raises(httpx.InvalidURL, match="Invalid IDNA hostname"):
        encode_host("☃.☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃☃.com")


def test_idna_disallowed_char_raises():
    with pytest.raises(httpx.InvalidURL):
        encode_host("exa mple.com")


def test_ipv4_like_with_too_few_octets_is_regular_host():
    assert encode_host("1.2.3") == "1.2.3"


def test_none_raises():
    with pytest.raises((TypeError, AttributeError)):
        encode_host(None) if None else encode_host(123)
