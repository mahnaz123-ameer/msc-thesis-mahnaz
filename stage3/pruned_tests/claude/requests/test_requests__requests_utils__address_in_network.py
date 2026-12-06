import pytest
from requests.utils import address_in_network


def test_ip_in_network_docstring_example():
    assert address_in_network("192.168.1.1", "192.168.1.0/24") is True


def test_ip_not_in_network_docstring_example():
    assert address_in_network("192.168.1.1", "192.168.100.0/24") is False




def test_ip_outside_class_a_network():
    assert address_in_network("11.0.0.1", "10.0.0.0/8") is False


def test_network_boundaries_slash_24():
    assert address_in_network("192.168.1.0", "192.168.1.0/24") is True
    assert address_in_network("192.168.1.255", "192.168.1.0/24") is True
    assert address_in_network("192.168.2.0", "192.168.1.0/24") is False


def test_slash_32_exact_match_only():
    assert address_in_network("8.8.8.8", "8.8.8.8/32") is True
    assert address_in_network("8.8.8.9", "8.8.8.8/32") is False












def test_invalid_network_address_raises_os_error():
    with pytest.raises(OSError):
        address_in_network("192.168.1.1", "999.999.1.0/24")


def test_network_without_mask_raises_value_error():
    with pytest.raises(ValueError):
        address_in_network("192.168.1.1", "192.168.1.0")




def test_none_ip_raises_type_error():
    with pytest.raises(TypeError):
        address_in_network(None, "192.168.1.0/24")
