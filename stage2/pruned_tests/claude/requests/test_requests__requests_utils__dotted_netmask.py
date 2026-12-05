import struct

import pytest
from requests.utils import dotted_netmask


def test_mask_24():
    assert dotted_netmask(24) == "255.255.255.0"


def test_mask_16():
    assert dotted_netmask(16) == "255.255.0.0"


def test_mask_8():
    assert dotted_netmask(8) == "255.0.0.0"


def test_mask_32():
    assert dotted_netmask(32) == "255.255.255.255"


def test_mask_0():
    assert dotted_netmask(0) == "0.0.0.0"


def test_mask_1():
    assert dotted_netmask(1) == "128.0.0.0"


def test_mask_31():
    assert dotted_netmask(31) == "255.255.255.254"


@pytest.mark.parametrize(
    "mask, expected",
    [
        (25, "255.255.255.128"),
        (26, "255.255.255.192"),
        (12, "255.240.0.0"),
        (20, "255.255.240.0"),
        (30, "255.255.255.252"),
    ],
)
def test_non_octet_masks(mask, expected):
    assert dotted_netmask(mask) == expected


def test_returns_string():
    assert isinstance(dotted_netmask(24), str)


def test_mask_above_32_raises():
    with pytest.raises(ValueError):
        dotted_netmask(33)


def test_negative_mask_raises():
    with pytest.raises((ValueError, struct.error, OverflowError)):
        dotted_netmask(-1)


def test_string_mask_raises_type_error():
    with pytest.raises(TypeError):
        dotted_netmask("24")


def test_none_mask_raises_type_error():
    with pytest.raises(TypeError):
        dotted_netmask(None)


def test_float_mask_raises_type_error():
    with pytest.raises(TypeError):
        dotted_netmask(24.0)
