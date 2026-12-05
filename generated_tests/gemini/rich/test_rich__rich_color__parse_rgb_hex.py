import pytest
from rich.color import parse_rgb_hex
from rich.color_triplet import ColorTriplet


def test_parse_rgb_hex_normal():
    # Test standard hex color strings
    assert parse_rgb_hex("000000") == ColorTriplet(0, 0, 0)
    assert parse_rgb_hex("ffffff") == ColorTriplet(255, 255, 255)
    assert parse_rgb_hex("FF0000") == ColorTriplet(255, 0, 0)
    assert parse_rgb_hex("00ff00") == ColorTriplet(0, 255, 0)
    assert parse_rgb_hex("0000FF") == ColorTriplet(0, 0, 255)
    assert parse_rgb_hex("123456") == ColorTriplet(18, 52, 86)


def test_parse_rgb_hex_invalid_length():
    # The function uses an assert statement for length validation
    with pytest.raises(AssertionError):
        parse_rgb_hex("12345")

    with pytest.raises(AssertionError):
        parse_rgb_hex("1234567")

    with pytest.raises(AssertionError):
        parse_rgb_hex("")


def test_parse_rgb_hex_invalid_characters():
    # Non-hex characters should raise ValueError during int conversion
    with pytest.raises(ValueError):
        parse_rgb_hex("12345g")

    with pytest.raises(ValueError):
        parse_rgb_hex("zzzzzz")
