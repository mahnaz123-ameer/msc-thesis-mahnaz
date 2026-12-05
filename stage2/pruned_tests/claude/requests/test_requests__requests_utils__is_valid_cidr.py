import pytest
from requests.utils import is_valid_cidr


@pytest.mark.parametrize(
    "value",
    ["192.168.1.0/24", "10.0.0.0/8", "0.0.0.0/1", "255.255.255.255/32", "127.0.0.1/32"],
)
def test_valid_cidrs(value):
    assert is_valid_cidr(value) is True


def test_no_slash():
    assert is_valid_cidr("192.168.1.0") is False


def test_multiple_slashes():
    assert is_valid_cidr("192.168.1.0/24/8") is False


def test_mask_zero_invalid():
    assert is_valid_cidr("192.168.1.0/0") is False


def test_mask_too_large():
    assert is_valid_cidr("192.168.1.0/33") is False


def test_negative_mask():
    assert is_valid_cidr("192.168.1.0/-1") is False


def test_non_numeric_mask():
    assert is_valid_cidr("192.168.1.0/abc") is False


def test_empty_mask():
    assert is_valid_cidr("192.168.1.0/") is False


def test_invalid_ip():
    assert is_valid_cidr("999.999.999.999/24") is False


def test_hostname_not_ip():
    assert is_valid_cidr("example.com/24") is False


def test_empty_ip_part():
    assert is_valid_cidr("/24") is False


def test_empty_string():
    assert is_valid_cidr("") is False


def test_ipv6_not_supported():
    assert is_valid_cidr("::1/128") is False


def test_mask_boundaries():
    assert is_valid_cidr("10.0.0.0/1") is True
    assert is_valid_cidr("10.0.0.0/32") is True


def test_non_string_raises():
    with pytest.raises(AttributeError):
        is_valid_cidr(None)
