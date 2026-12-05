import pytest
from fraud import validate_pin


def test_matching_string_pins():
    assert validate_pin("1234", "1234") is True


def test_matching_int_pins():
    assert validate_pin(1234, 1234) is True


def test_int_and_string_match():
    assert validate_pin(1234, "1234") is True
    assert validate_pin("1234", 1234) is True


def test_mismatched_pins():
    assert validate_pin("1234", "4321") is False


def test_leading_zero_string_vs_int_mismatch():
    assert validate_pin("0123", 123) is False


def test_leading_zero_strings_match():
    assert validate_pin("0000", "0000") is True


def test_whitespace_not_ignored():
    assert validate_pin("1234", " 1234") is False


def test_different_length():
    assert validate_pin("1234", "12345") is False


def test_empty_stored_pin():
    assert validate_pin("", "1234") is False


def test_empty_entered_pin():
    assert validate_pin("1234", "") is False


def test_both_empty():
    assert validate_pin("", "") is False


def test_none_stored_pin():
    assert validate_pin(None, "1234") is False


def test_none_entered_pin():
    assert validate_pin("1234", None) is False


def test_zero_int_pin_is_falsy():
    assert validate_pin(0, 0) is False
