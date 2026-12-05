import pytest
from fees import calculate_late_fine


def test_calculate_late_fine_normal():
    # Normal case with default fine per day (100)
    assert calculate_late_fine(5) == 500


def test_calculate_late_fine_custom_rate():
    # Normal case with a custom fine per day
    assert calculate_late_fine(5, 50) == 250


def test_calculate_late_fine_zero_days():
    # Edge case: zero days late should result in zero fine
    assert calculate_late_fine(0) == 0


def test_calculate_late_fine_zero_rate():
    # Edge case: zero fine rate should result in zero fine regardless of days
    assert calculate_late_fine(10, 0) == 0


def test_calculate_late_fine_negative_days():
    # Invalid input: negative days late should return None
    assert calculate_late_fine(-1) is None
    assert calculate_late_fine(-5, 150) is None


def test_calculate_late_fine_negative_rate():
    # Edge/Invalid input: negative fine rate (mathematically allowed by function logic)
    assert calculate_late_fine(5, -100) == -500
