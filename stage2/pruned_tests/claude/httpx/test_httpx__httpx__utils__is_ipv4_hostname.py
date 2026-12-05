import pytest
from httpx._utils import is_ipv4_hostname


@pytest.mark.parametrize(
    "hostname",
    ["127.0.0.1", "0.0.0.0", "255.255.255.255", "192.168.1.1", "8.8.8.8", "10.0.0.255"],
)
def test_valid_ipv4_addresses(hostname):
    assert is_ipv4_hostname(hostname) is True


def test_ipv4_with_cidr_suffix():
    assert is_ipv4_hostname("192.168.0.0/24") is True


def test_ipv4_with_slash_and_anything_after():
    assert is_ipv4_hostname("10.0.0.1/whatever") is True


def test_ipv4_trailing_slash():
    assert is_ipv4_hostname("127.0.0.1/") is True


@pytest.mark.parametrize(
    "hostname",
    ["localhost", "example.com", "www.example.org", "my-host"],
)
def test_domain_names_are_not_ipv4(hostname):
    assert is_ipv4_hostname(hostname) is False


@pytest.mark.parametrize("hostname", ["::1", "2001:db8::1", "fe80::1/64"])
def test_ipv6_addresses_are_not_ipv4(hostname):
    assert is_ipv4_hostname(hostname) is False


@pytest.mark.parametrize(
    "hostname",
    ["256.0.0.1", "1.2.3", "1.2.3.4.5", "1.2.3.-1", "a.b.c.d", "1..2.3"],
)
def test_malformed_ipv4_addresses(hostname):
    assert is_ipv4_hostname(hostname) is False


def test_empty_string():
    assert is_ipv4_hostname("") is False


def test_only_slash():
    assert is_ipv4_hostname("/24") is False


def test_whitespace_around_address():
    assert is_ipv4_hostname(" 127.0.0.1 ") is False


def test_ipv4_with_port_is_not_ipv4():
    assert is_ipv4_hostname("127.0.0.1:8080") is False


def test_none_returns_false():
    assert is_ipv4_hostname(None) is False


def test_integer_returns_false():
    assert is_ipv4_hostname(2130706433) is False


def test_bytes_returns_false():
    assert is_ipv4_hostname(b"127.0.0.1") is False


def test_returns_bool():
    assert isinstance(is_ipv4_hostname("1.1.1.1"), bool)
    assert isinstance(is_ipv4_hostname("nope"), bool)
