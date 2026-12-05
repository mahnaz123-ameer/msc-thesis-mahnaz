import pytest
from httpx._utils import is_ipv4_hostname


@pytest.mark.parametrize(
    "hostname",
    [
        "127.0.0.1",
        "192.168.1.1",
        "0.0.0.0",
        "255.255.255.255",
        "8.8.8.8",
    ],
)
def test_is_ipv4_hostname_valid(hostname: str) -> None:
    assert is_ipv4_hostname(hostname) is True


@pytest.mark.parametrize(
    "hostname",
    [
        "127.0.0.1/24",
        "192.168.1.1/32",
        "10.0.0.0/8",
    ],
)
def test_is_ipv4_hostname_with_cidr(hostname: str) -> None:
    assert is_ipv4_hostname(hostname) is True


@pytest.mark.parametrize(
    "hostname",
    [
        "example.com",
        "localhost",
        "256.0.0.1",
        "192.168.1",
        "192.168.1.1.1",
        "abc.def.ghi.jkl",
        "::1",
        "2001:db8::",
        "",
        "   ",
        "127.0.0.1/33",
        "invalid/127.0.0.1",
    ],
)
def test_is_ipv4_hostname_invalid(hostname: str) -> None:
    assert is_ipv4_hostname(hostname) is False
