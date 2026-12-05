import pytest
from fraud import validate_pin


def test_validate_pin_exact_match():
    assert validate_pin("1234", "1234") is True


def test_validate_pin_integer_inputs():
    assert validate_pin(1234, 1234) is True


def test_validate_pin_mixed_types_matching_values():
    assert validate_pin(1234, "1234") is True
    assert validate_pin("1234", 1234) is True


def test_validate_pin_mismatched_pins():
    assert validate_pin("1234", "5678") is False
    assert validate_pin(1234, 5678) is False
    assert validate_pin("1234", "1235") is False


def test_validate_pin_empty_stored_pin():
    assert validate_pin("", "1234") is False
    assert validate_pin(None, "1234") is False


def test_validate_pin_empty_entered_pin():
    assert validate_pin("1234", "") is False
    assert validate_pin("1234", None) is False


def test_validate_pin_both_empty():
    assert validate_pin("", "") is False
    assert validate_pin(None, None) is False
    assert validate_pin("", None) is False
