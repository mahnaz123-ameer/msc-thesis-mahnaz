import pytest
from httpx._utils import is_ipv6_hostname




def test_ipv6_with_prefix_length():
    assert is_ipv6_hostname("2001:db8::/32") is True






@pytest.mark.parametrize("hostname", ["127.0.0.1",  ])
def test_ipv4_addresses_are_not_ipv6(hostname):
    assert is_ipv6_hostname(hostname) is False














def test_none_returns_false():
    assert is_ipv6_hostname(None) is False


def test_integer_returns_false():
    assert is_ipv6_hostname(1) is False


def test_bytes_returns_false():
    assert is_ipv6_hostname(b"::1") is False


def test_returns_bool():
    assert isinstance(is_ipv6_hostname("::1"), bool)
    assert isinstance(is_ipv6_hostname("nope"), bool)
