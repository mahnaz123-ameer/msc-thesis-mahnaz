import pytest
from httpx._utils import is_ipv4_hostname




@pytest.mark.parametrize(
    "hostname",
    [
        "127.0.0.1/24",
        
        
    ],
)
def test_is_ipv4_hostname_with_cidr(hostname: str) -> None:
    assert is_ipv4_hostname(hostname) is True


@pytest.mark.parametrize(
    "hostname",
    [
        
        
        
        
        
        
        
        
        
        
        "127.0.0.1/33",
        "invalid/127.0.0.1",
    ],
)
def test_is_ipv4_hostname_invalid(hostname: str) -> None:
    assert is_ipv4_hostname(hostname) is False
