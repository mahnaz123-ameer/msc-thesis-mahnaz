import pytest

from black.numerics import format_hex


def test_lowercase_digits_uppercased():
    assert format_hex("0xabcdef") == "0xABCDEF"


def test_already_uppercase_unchanged():
    assert format_hex("0x12B3") == "0x12B3"


def test_mixed_case():
    assert format_hex("0x1a2B") == "0x1A2B"


def test_prefix_case_preserved():
    assert format_hex("0Xab") == "0XAB"
    assert format_hex("0xab") == "0xAB"


def test_digits_only():
    assert format_hex("0x123") == "0x123"


def test_underscores_preserved():
    assert format_hex("0xdead_beef") == "0xDEAD_BEEF"


def test_prefix_only():
    assert format_hex("0x") == "0x"


def test_short_strings():
    assert format_hex("") == ""
    assert format_hex("0") == "0"


def test_long_suffix_l_uppercased():
    assert format_hex("0xffl") == "0xFFL"


def test_non_string_raises():
    with pytest.raises(TypeError):
        format_hex(255)


def test_none_raises():
    with pytest.raises(TypeError):
        format_hex(None)
