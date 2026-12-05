import pytest
from httpx._utils import is_ipv6_hostname


@pytest.mark.parametrize(
    "hostname",
    [
        "::1",
        "2001:db8::1",
        "fe80::1ff:fe23:4567:890a",
        "::",
        "2001:db8:3333:4444:5555:6666:7777:8888",
        ":ffff:192.0.2.1",
    ],
)
def test_valid_ipv6_hostnames(hostname: str) -> None:
    assert is_ipv6_hostname(hostname) is True


@pytest.mark.parametrize(
    "hostname",
    [
        "::1/64",
        "2001:db8::1/128",
        "fe80::1ff:fe23:4567:890a/32",
    ],
)
def test_valid_ipv6_hostnames_with_subnet(hostname: str) -> None:
    assert is_ipv6_hostname(hostname) is True


@pytest.mark.parametrize(
    "hostname",
    [
        "127.0.0.1",
        "192.168.1.1",
        "example.com",
        "localhost",
        "2001:db8::g",  # Invalid hex character 'g'
        "2001:db8:::1",  # Multiple double colons
        "not-an-ip",
        "",
        " / ",
    ],
)
def test_invalid_ipv6_hostnames(hostname: str) -> None:
    assert is_ipv6_hostname(hostname) is False


@pytest.mark.parametrize(
    "hostname",
    [
        "127.0.0.1/24",
        "example.com/8",
    ],
)
def test_invalid_ipv4_and_domains_with_subnet(hostname: str) -> None:
    assert is_ipv6_hostname(hostname) is False
