from billing import apply_discount
import pytest


def test_normal_discount():
    # 10% discount on 100.0
    assert apply_discount(100.0, 10.0) == 90.0


def test_normal_discount_with_reason():
    # 20% discount on 200.0 with a reason provided
    assert apply_discount(200.0, 20.0, reason="Insurance adjustment") == 160.0


def test_zero_discount():
    # 0% discount should return the original bill rounded to 2 decimal places
    assert apply_discount(150.50, 0.0) == 150.50


def test_full_discount():
    # 100% discount should result in 0.0
    assert apply_discount(500.0, 100.0) == 0.0


def test_zero_bill():
    # Zero bill amount with a valid discount
    assert apply_discount(0.0, 15.0) == 0.0


def test_rounding_precision():
    # Test a case where rounding to 2 decimal places is necessary
    # 33.33% discount on 100.0 -> 100 - 33.33 = 66.67
    assert apply_discount(100.0, 33.33) == 66.67


def test_negative_bill():
    # Bill cannot be negative
    assert apply_discount(-50.0, 10.0) is None


def test_negative_discount():
    # Discount percentage cannot be negative
    assert apply_discount(100.0, -5.0) is None


def test_discount_greater_than_100():
    # Discount percentage cannot exceed 100
    assert apply_discount(100.0, 105.0) is None
