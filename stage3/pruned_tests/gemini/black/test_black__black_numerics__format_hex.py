import pytest
from black.numerics import format_hex


def test_format_hex_normal_lowercase():
    assert format_hex("0x12b3") == "0x12B3"








def test_format_hex_short_string():
    assert format_hex("0") == "0"
    assert format_hex("") == ""






def test_format_hex_non_string_input():
    with pytest.raises(TypeError):
        format_hex(None)  # type: ignore
    with pytest.raises(TypeError):
        format_hex(12345)  # type: ignore
