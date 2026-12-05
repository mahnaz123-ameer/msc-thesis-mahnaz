import pytest
from requests.utils import address_in_network


def test_address_in_network_ipv4_match():
    # IP is within the /24 subnet
    assert address_in_network("192.168.1.1", "192.168.1.0/24") is True


def test_address_in_network_ipv4_no_match():
    # IP is outside the /24 subnet
    assert address_in_network("192.168.1.1", "192.168.100.0/24") is False


def test_address_in_network_boundary_cases():
    # First and last usable / broadcast addresses in a /24 network
    assert address_in_network("10.0.0.0", "10.0.0.0/24") is True
    assert address_in_network("10.0.0.255", "10.0.0.0/24") is True
    assert address_in_network("10.0.1.0", "10.0.0.0/24") is False


def test_address_in_network_different_subnet_masks():
    # /32 network (exact single IP match)
    assert address_in_network("127.0.0.1", "127.0.0.1/32") is True
    assert address_in_network("127.0.0.2", "127.0.0.1/32") is False

    # /0 network (matches any IPv4)
    assert address_in_network("8.8.8.8", "0.0.0.0/0") is True
    assert address_in_network("192.168.1.1", "0.0.0.0/0") is True


def test_address_in_network_invalid_ip():
    # Invalid IP format should raise an exception (socket.error or OSError)
    with pytest.raises((socket_error(), OSError, ValueError)):
        address_in_network("invalid_ip", "192.168.1.0/24")


def test_address_in_network_invalid_net_format():
    # Missing subnet mask or malformed net string
    with pytest.raises((ValueError, AttributeError)):
        address_in_network("192.168.1.1", "192.168.1.0")


def test_address_in_network_invalid_netmask_bits():
    # Invalid integer for bits
    with pytest.raises((ValueError, TypeError)):
        address_in_network("192.168.1.1", "192.168.1.0/invalid")


# Helper to avoid importing socket explicitly in the test body if not desired,
# but standard socket.error is fine too.
def socket_error():
    import socket
    return socket.error
