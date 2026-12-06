import pytest
from httpx._utils import is_ipv6_hostname


@pytest.mark.parametrize(
    "hostname",
    [
        
        
        
        
        
        ":ffff:192.0.2.1",
    ],
)
def test_valid_ipv6_hostnames(hostname: str) -> None:
    assert is_ipv6_hostname(hostname) is True


@pytest.mark.parametrize(
    "hostname",
    [
        "::1/64",
        
        
    ],
)
def test_valid_ipv6_hostnames_with_subnet(hostname: str) -> None:
    assert is_ipv6_hostname(hostname) is True


@pytest.mark.parametrize(
    "hostname",
    [
        "127.0.0.1",
        
        
        
          # Invalid hex character 'g'
          # Multiple double colons
        
        
        
    ],
)
def test_invalid_ipv6_hostnames(hostname: str) -> None:
    assert is_ipv6_hostname(hostname) is False


