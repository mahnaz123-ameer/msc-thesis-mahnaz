import pytest
from requests.utils import is_ipv4_address


@pytest.mark.parametrize(
    "ip",
    ["192.168.1.1",     ],
)
def test_valid_ipv4_addresses(ip):
    assert is_ipv4_address(ip) is True




@pytest.mark.parametrize(
    "ip",
    [
        "256.0.0.1",
        
        
        
        
        
        
        
    ],
)
def test_invalid_ipv4_addresses(ip):
    assert is_ipv4_address(ip) is False


def test_returns_bool():
    assert isinstance(is_ipv4_address("1.1.1.1"), bool)
    assert isinstance(is_ipv4_address("nope"), bool)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        is_ipv4_address(None)


def test_integer_raises_type_error():
    with pytest.raises(TypeError):
        is_ipv4_address(3232235777)


def test_embedded_null_raises():
    with pytest.raises((ValueError, TypeError)):
        is_ipv4_address("1.2.3.4\x00")
