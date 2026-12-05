import pytest

from rich.color import parse_rgb_hex


def test_pure_red():
    assert parse_rgb_hex("ff0000") == (255, 0, 0)


def test_pure_green():
    assert parse_rgb_hex("00ff00") == (0, 255, 0)


def test_pure_blue():
    assert parse_rgb_hex("0000ff") == (0, 0, 255)


def test_black():
    assert parse_rgb_hex("000000") == (0, 0, 0)


def test_white_uppercase():
    assert parse_rgb_hex("FFFFFF") == (255, 255, 255)


def test_mixed_case():
    assert parse_rgb_hex("1a2B3c") == (26, 43, 60)


def test_named_fields():
    color = parse_rgb_hex("102030")
    assert color.red == 16
    assert color.green == 32
    assert color.blue == 48


def test_returns_color_triplet():
    assert type(parse_rgb_hex("abcdef")).__name__ == "ColorTriplet"


def test_too_short_raises_assertion_error():
    with pytest.raises(AssertionError):
        parse_rgb_hex("fff")


def test_too_long_raises_assertion_error():
    with pytest.raises(AssertionError):
        parse_rgb_hex("#ff0000")


def test_empty_raises_assertion_error():
    with pytest.raises(AssertionError):
        parse_rgb_hex("")


def test_non_hex_characters_raise_value_error():
    with pytest.raises(ValueError):
        parse_rgb_hex("gggggg")


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        parse_rgb_hex(None)
