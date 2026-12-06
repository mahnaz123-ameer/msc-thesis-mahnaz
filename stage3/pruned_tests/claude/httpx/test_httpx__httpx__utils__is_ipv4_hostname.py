import pytest
from httpx._utils import is_ipv4_hostname




def test_ipv4_with_cidr_suffix():
    assert is_ipv4_hostname("192.168.0.0/24") is True






@pytest.mark.parametrize(
    "hostname",
    ["localhost",   ],
)
def test_domain_names_are_not_ipv4(hostname):
    assert is_ipv4_hostname(hostname) is False














def test_none_returns_false():
    assert is_ipv4_hostname(None) is False


def test_integer_returns_false():
    assert is_ipv4_hostname(2130706433) is False


def test_bytes_returns_false():
    assert is_ipv4_hostname(b"127.0.0.1") is False


def test_returns_bool():
    assert isinstance(is_ipv4_hostname("1.1.1.1"), bool)
    assert isinstance(is_ipv4_hostname("nope"), bool)
