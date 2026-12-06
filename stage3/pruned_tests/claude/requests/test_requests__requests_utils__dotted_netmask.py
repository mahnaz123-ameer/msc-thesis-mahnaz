import struct

import pytest
from requests.utils import dotted_netmask


def test_mask_24():
    assert dotted_netmask(24) == "255.255.255.0"
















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
