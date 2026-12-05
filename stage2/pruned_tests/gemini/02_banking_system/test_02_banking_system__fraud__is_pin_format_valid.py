import pytest
from fraud import is_pin_format_valid


def test_valid_4_digit_pin():
    assert is_pin_format_valid("1234") is True


def test_valid_5_digit_pin():
    assert is_pin_format_valid("12345") is True


def test_valid_6_digit_pin():
    assert is_pin_format_valid("123456") is True


def test_valid_integer_pin():
    assert is_pin_format_valid(1234) is True
    assert is_pin_format_valid(987654) is True


def test_invalid_too_short_pin():
    assert is_pin_format_valid("123") is False
    assert is_pin_format_valid(123) is False


def test_invalid_too_long_pin():
    assert is_pin_format_valid("1234567") is False
    assert is_pin_format_valid(1234567) is False


def test_invalid_non_digit_characters():
    assert is_pin_format_valid("12a4") is False
    assert is_pin_format_valid("12-4") is False
    assert is_pin_format_valid(" 123") is False


def test_invalid_empty_pin():
    assert is_pin_format_valid("") is False


def test_invalid_negative_number():
    # "-1234" has length 5, but contains a minus sign '-' which is not a digit
    assert is_pin_format_valid(-1234) is False
    assert is_pin_format_valid("-1234") is False
