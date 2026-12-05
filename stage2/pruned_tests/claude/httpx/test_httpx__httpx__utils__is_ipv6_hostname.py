import pytest
from httpx._utils import is_ipv6_hostname


@pytest.mark.parametrize(
    "hostname",
    [
        "::1",
        "::",
        "2001:db8::1",
        "fe80::1",
        "2001:0db8:85a3:0000:0000:8a2e:0370:7334",
        "::ffff:192.168.1.1",
    ],
)
def test_valid_ipv6_addresses(hostname):
    assert is_ipv6_hostname(hostname) is True


def test_ipv6_with_prefix_length():
    assert is_ipv6_hostname("2001:db8::/32") is True


def test_ipv6_with_slash_and_anything_after():
    assert is_ipv6_hostname("fe80::1/whatever") is True


def test_uppercase_ipv6():
    assert is_ipv6_hostname("2001:DB8::ABCD") is True


@pytest.mark.parametrize("hostname", ["127.0.0.1", "192.168.0.0/24", "0.0.0.0"])
def test_ipv4_addresses_are_not_ipv6(hostname):
    assert is_ipv6_hostname(hostname) is False


@pytest.mark.parametrize("hostname", ["localhost", "example.com", "ip6-localhost"])
def test_domain_names_are_not_ipv6(hostname):
    assert is_ipv6_hostname(hostname) is False


@pytest.mark.parametrize(
    "hostname",
    [
        "2001:db8::1::1",
        "12345::1",
        "gggg::1",
        "1:2:3:4:5:6:7:8:9",
        ":::",
    ],
)
def test_malformed_ipv6_addresses(hostname):
    assert is_ipv6_hostname(hostname) is False


def test_bracketed_ipv6_is_not_accepted():
    assert is_ipv6_hostname("[::1]") is False


def test_ipv6_with_port_is_not_accepted():
    assert is_ipv6_hostname("[::1]:8080") is False


def test_empty_string():
    assert is_ipv6_hostname("") is False


def test_only_slash():
    assert is_ipv6_hostname("/64") is False


def test_none_returns_false():
    assert is_ipv6_hostname(None) is False


def test_integer_returns_false():
    assert is_ipv6_hostname(1) is False


def test_bytes_returns_false():
    assert is_ipv6_hostname(b"::1") is False


def test_returns_bool():
    assert isinstance(is_ipv6_hostname("::1"), bool)
    assert isinstance(is_ipv6_hostname("nope"), bool)
