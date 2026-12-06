import pytest
from requests.utils import dotted_netmask


def test_dotted_netmask_standard_values():
    assert dotted_netmask(24) == "255.255.255.0"
    assert dotted_netmask(16) == "255.255.0.0"
    assert dotted_netmask(8) == "255.0.0.0"
    assert dotted_netmask(32) == "255.255.255.255"
    assert dotted_netmask(0) == "0.0.0.0"


def test_dotted_netmask_all_valid_lengths():
    # Test every possible CIDR prefix length from 0 to 32
    expected_results = {
        0: "0.0.0.0",
        1: "128.0.0.0",
        2: "192.0.0.0",
        3: "224.0.0.0",
        4: "240.0.0.0",
        5: "248.0.0.0",
        6: "252.0.0.0",
        7: "254.0.0.0",
        8: "255.0.0.0",
        9: "255.128.0.0",
        10: "255.192.0.0",
        11: "255.224.0.0",
        12: "255.240.0.0",
        13: "255.248.0.0",
        14: "255.252.0.0",
        15: "255.254.0.0",
        16: "255.255.0.0",
        17: "255.255.128.0",
        18: "255.255.192.0",
        19: "255.255.224.0",
        20: "255.255.240.0",
        21: "255.255.248.0",
        22: "255.255.252.0",
        23: "255.255.254.0",
        24: "255.255.255.0",
        25: "255.255.255.128",
        26: "255.255.255.192",
        27: "255.255.255.224",
        28: "255.255.255.240",
        29: "255.255.255.248",
        30: "255.255.255.252",
        31: "255.255.255.254",
        32: "255.255.255.255",
    }

    for mask, expected in expected_results.items():
        assert dotted_netmask(mask) == expected


def test_dotted_netmask_invalid_inputs():
    # Negative masks cause a shift count out of range or negative shift in Python
    with pytest.raises(Exception):
        dotted_netmask(-1)

    # Masks greater than 32 cause negative or invalid bit shifts
    with pytest.raises(Exception):
        dotted_netmask(33)

    # Non-integer inputs should raise a TypeError
    with pytest.raises(TypeError):
        dotted_netmask("24")  # type: ignore

    with pytest.raises(TypeError):
        dotted_netmask(None)  # type: ignore
