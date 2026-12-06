import pytest
from fare import calculate_platform_cut


def test_calculate_platform_cut_normal():
    # Test standard fare and default platform percentage (20%)
    assert calculate_platform_cut(100.0) == 20.00
    assert calculate_platform_cut(50.50) == 10.10
    assert calculate_platform_cut(15.25) == 3.05


def test_calculate_platform_cut_custom_percentage():
    # Test with custom platform percentages
    assert calculate_platform_cut(100.0, platform_percent=15) == 15.00
    assert calculate_platform_cut(200.0, platform_percent=12.5) == 25.00
    assert calculate_platform_cut(80.0, platform_percent=0) == 0.00


def test_calculate_platform_cut_rounding():
    # Test rounding behavior to 2 decimal places
    # 33.33 * 0.20 = 6.666 -> rounds to 6.67
    assert calculate_platform_cut(33.33) == 6.67
    # 10.05 * 0.15 = 1.5075 -> rounds to 1.51
    assert calculate_platform_cut(10.05, platform_percent=15) == 1.51


def test_calculate_platform_cut_zero_fare():
    # Fare of zero should return None
    assert calculate_platform_cut(0) is None
    assert calculate_platform_cut(0.0) is None


def test_calculate_platform_cut_negative_fare():
    # Negative fare should return None
    assert calculate_platform_cut(-10.0) is None
    assert calculate_platform_cut(-100.50) is None
