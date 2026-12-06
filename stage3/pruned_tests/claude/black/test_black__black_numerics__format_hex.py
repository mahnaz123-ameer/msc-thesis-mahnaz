import pytest

from black.numerics import format_hex


def test_lowercase_digits_uppercased():
    assert format_hex("0xabcdef") == "0xABCDEF"






def test_prefix_case_preserved():
    assert format_hex("0Xab") == "0XAB"
    assert format_hex("0xab") == "0xAB"












def test_non_string_raises():
    with pytest.raises(TypeError):
        format_hex(255)


def test_none_raises():
    with pytest.raises(TypeError):
        format_hex(None)
