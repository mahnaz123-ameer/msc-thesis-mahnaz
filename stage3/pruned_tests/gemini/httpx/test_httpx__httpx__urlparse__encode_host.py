import pytest
from httpx import InvalidURL
from httpx._urlparse import encode_host


def test_encode_host_empty():
    assert encode_host("") == ""


def test_encode_host_ipv4():
    assert encode_host("192.168.0.1") == "192.168.0.1"




def test_encode_host_ipv6():
    assert encode_host("[::1]") == "::1"




def test_encode_host_ascii_lowercased():
    assert encode_host("Example.COM") == "example.com"


def test_encode_host_idna_punycode():
    assert encode_host("bücher.example") == "xn--bcher-kva.example"


def test_encode_host_invalid_idna_raises():
    with pytest.raises(InvalidURL, match="Invalid IDNA"):
        encode_host("xn--invalid-punycode-é")
