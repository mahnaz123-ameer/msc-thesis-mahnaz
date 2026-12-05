import pytest
from medicine import calculate_dosage


def test_basic_dosage():
    assert calculate_dosage(70, 10, 2) == 350.0


def test_single_daily_dose():
    assert calculate_dosage(50, 2, 1) == 100


def test_rounding_to_two_decimals():
    assert calculate_dosage(10, 1, 3) == 3.33


def test_float_inputs():
    assert calculate_dosage(12.5, 0.4, 2) == 2.5


def test_small_values():
    assert calculate_dosage(0.5, 0.01, 1) == 0.01


def test_zero_weight_returns_none():
    assert calculate_dosage(0, 10, 2) is None


def test_negative_weight_returns_none():
    assert calculate_dosage(-5, 10, 2) is None


def test_zero_dose_returns_none():
    assert calculate_dosage(70, 0, 2) is None


def test_negative_dose_returns_none():
    assert calculate_dosage(70, -1, 2) is None


def test_zero_frequency_returns_none():
    assert calculate_dosage(70, 10, 0) is None


def test_negative_frequency_returns_none():
    assert calculate_dosage(70, 10, -3) is None


def test_string_input_raises():
    with pytest.raises(TypeError):
        calculate_dosage("70", 10, 2)


def test_none_input_raises():
    with pytest.raises(TypeError):
        calculate_dosage(None, 10, 2)
