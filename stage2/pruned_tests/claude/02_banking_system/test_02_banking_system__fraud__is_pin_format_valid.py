import pytest

from fraud import is_pin_format_valid


@pytest.mark.parametrize("pin", ["1234", "12345", "123456"])
def test_valid_string_pins(pin):
    assert is_pin_format_valid(pin) is True


def test_valid_integer_pin():
    assert is_pin_format_valid(1234) is True


def test_valid_six_digit_integer_pin():
    assert is_pin_format_valid(987654) is True


def test_leading_zeros_string_valid():
    assert is_pin_format_valid("0012") is True


def test_leading_zeros_integer_loses_digits():
    # int 12 -> "12" which is too short
    assert is_pin_format_valid(12) is False


def test_three_digits_too_short():
    assert is_pin_format_valid("123") is False


def test_seven_digits_too_long():
    assert is_pin_format_valid("1234567") is False


def test_empty_string_invalid():
    assert is_pin_format_valid("") is False


def test_letters_invalid():
    assert is_pin_format_valid("12a4") is False


def test_spaces_invalid():
    assert is_pin_format_valid("12 34") is False
    assert is_pin_format_valid(" 1234") is False


def test_negative_integer_invalid():
    assert is_pin_format_valid(-1234) is False


def test_float_invalid():
    assert is_pin_format_valid(1234.0) is False


def test_none_invalid():
    assert is_pin_format_valid(None) is False


def test_symbols_invalid():
    assert is_pin_format_valid("12-34") is False


def test_bool_invalid():
    assert is_pin_format_valid(True) is False


def test_list_invalid():
    assert is_pin_format_valid([1, 2, 3, 4]) is False
