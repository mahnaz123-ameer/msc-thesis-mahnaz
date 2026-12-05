from requests.utils import is_ipv4_address
import pytest


def test_valid_ipv4_addresses():
    """Test standard valid IPv4 addresses."""
    assert is_ipv4_address("192.168.1.1") is True
    assert is_ipv4_address("127.0.0.1") is True
    assert is_ipv4_address("0.0.0.0") is True
    assert is_ipv4_address("255.255.255.255") is True


def test_invalid_ipv4_addresses_out_of_range():
    """Test strings that look like IP addresses but have segments out of range (0-255)."""
    assert is_ipv4_address("256.100.100.100") is False
    assert is_ipv4_address("192.168.1.256") is False
    assert is_ipv4_address("-1.0.0.0") is False


def test_invalid_ipv4_addresses_wrong_format():
    """Test malformed IP strings or extra/missing octets."""
    assert is_ipv4_address("192.168.1") is False
    assert is_ipv4_address("192.168.1.1.1") is False
    assert is_ipv4_address("192.168..1") is False
    assert is_ipv4_address(".192.168.1.1") is False
    assert is_ipv4_address("192.168.1.1.") is False


def test_invalid_ipv4_non_numeric_strings():
    """Test strings containing letters or special characters."""
    assert is_ipv4_address("abc.def.ghi.jkl") is False
    assert is_ipv4_address("192.168.1.a") is False
    assert is_ipv4_address("192.168.1.1/24") is False
    assert is_ipv4_address("") is False
    assert is_ipv4_address("   ") is False


def test_ipv6_addresses_return_false():
    """Test that IPv6 addresses return False."""
    assert is_ipv4_address("2001:db8::68") is False
    assert is_ipv4_address("::1") is False


def test_edge_cases_socket_inet_aton_quirks():
    """
    Test edge cases accepted or rejected by socket.inet_aton.
    Note: socket.inet_aton in some platforms accepts fewer than 4 parts
    or octet overflows differently, but we test typical robust behavior.
    """
    # Just a number might be interpreted by inet_aton as a 32-bit integer on some systems,
    # but strictly checking standard dotted-quad format behavior:
    assert is_ipv4_address("192.168.1") is False
