import pytest
from fees import apply_scholarship


def test_apply_scholarship_normal_case():
    # 20% scholarship on 1000.0 fee -> 800.0
    assert apply_scholarship(1000.0, 20) == 800.0


def test_apply_scholarship_zero_percent():
    # 0% scholarship should return the original fee
    assert apply_scholarship(500.0, 0) == 500.0


def test_apply_scholarship_full_percent():
    # 100% scholarship should result in 0.0 fee
    assert apply_scholarship(1250.50, 100) == 0.0


def test_apply_scholarship_zero_fee():
    # 50% scholarship on 0 fee -> 0.0
    assert apply_scholarship(0.0, 50) == 0.0


def test_apply_scholarship_rounding():
    # 33% scholarship on 100.0 fee -> 67.0
    assert apply_scholarship(100.0, 33) == 67.0
    # Floating point precision handling: 33.33% on 100.0 -> 66.67
    assert apply_scholarship(100.0, 33.33) == 66.67


def test_apply_scholarship_negative_percent():
    # Scholarship percentage below 0 is invalid
    assert apply_scholarship(1000.0, -10) is None


def test_apply_scholarship_excess_percent():
    # Scholarship percentage above 100 is invalid
    assert apply_scholarship(1000.0, 101) is None


def test_apply_scholarship_negative_fee():
    # Fee below 0 is invalid
    assert apply_scholarship(-100.0, 20) is None
