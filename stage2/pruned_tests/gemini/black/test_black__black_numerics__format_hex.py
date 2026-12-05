import pytest
from black.numerics import format_hex


def test_format_hex_normal_lowercase():
    assert format_hex("0x12b3") == "0x12B3"


def test_format_hex_normal_mixed_case():
    assert format_hex("0xaB3d") == "0xAB3D"


def test_format_hex_already_uppercase():
    assert format_hex("0x12B3") == "0x12B3"


def test_format_hex_exact_prefix_only():
    assert format_hex("0x") == "0x"


def test_format_hex_short_string():
    assert format_hex("0") == "0"
    assert format_hex("") == ""


def test_format_hex_different_prefix():
    # The function simply slices text[:2] and text[2:] without validating "0x"
    assert format_hex("1xab") == "1xAB"


def test_format_hex_long_string():
    assert format_hex("0xabcdef1234567890") == "0xABCDEF1234567890"


def test_format_hex_non_string_input():
    with pytest.raises(TypeError):
        format_hex(None)  # type: ignore
    with pytest.raises(TypeError):
        format_hex(12345)  # type: ignore
