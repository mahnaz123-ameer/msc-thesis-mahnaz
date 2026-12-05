import pytest
from requests.utils import address_in_network


def test_ip_in_network_docstring_example():
    assert address_in_network("192.168.1.1", "192.168.1.0/24") is True


def test_ip_not_in_network_docstring_example():
    assert address_in_network("192.168.1.1", "192.168.100.0/24") is False


def test_ip_in_class_a_network():
    assert address_in_network("10.20.30.40", "10.0.0.0/8") is True


def test_ip_outside_class_a_network():
    assert address_in_network("11.0.0.1", "10.0.0.0/8") is False


def test_network_boundaries_slash_24():
    assert address_in_network("192.168.1.0", "192.168.1.0/24") is True
    assert address_in_network("192.168.1.255", "192.168.1.0/24") is True
    assert address_in_network("192.168.2.0", "192.168.1.0/24") is False


def test_slash_32_exact_match_only():
    assert address_in_network("8.8.8.8", "8.8.8.8/32") is True
    assert address_in_network("8.8.8.9", "8.8.8.8/32") is False


def test_slash_zero_matches_everything():
    assert address_in_network("1.2.3.4", "0.0.0.0/0") is True
    assert address_in_network("255.255.255.255", "10.0.0.0/0") is True


def test_non_octet_aligned_mask():
    assert address_in_network("172.16.5.1", "172.16.0.0/12") is True
    assert address_in_network("172.32.0.1", "172.16.0.0/12") is False


def test_network_address_with_host_bits_set():
    assert address_in_network("192.168.1.77", "192.168.1.5/24") is True


def test_slash_25_halves():
    assert address_in_network("192.168.1.127", "192.168.1.0/25") is True
    assert address_in_network("192.168.1.128", "192.168.1.0/25") is False


def test_invalid_ip_raises_os_error():
    with pytest.raises(OSError):
        address_in_network("not.an.ip", "192.168.1.0/24")


def test_invalid_network_address_raises_os_error():
    with pytest.raises(OSError):
        address_in_network("192.168.1.1", "999.999.1.0/24")


def test_network_without_mask_raises_value_error():
    with pytest.raises(ValueError):
        address_in_network("192.168.1.1", "192.168.1.0")


def test_non_numeric_mask_raises_value_error():
    with pytest.raises(ValueError):
        address_in_network("192.168.1.1", "192.168.1.0/abc")


def test_none_ip_raises_type_error():
    with pytest.raises(TypeError):
        address_in_network(None, "192.168.1.0/24")
