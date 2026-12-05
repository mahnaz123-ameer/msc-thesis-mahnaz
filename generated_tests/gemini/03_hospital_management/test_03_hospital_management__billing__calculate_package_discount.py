import pytest
from unittest.mock import patch
from billing import calculate_package_discount

@patch('billing.apply_discount')
def test_calculate_package_discount_maternity(mock_apply_discount):
    mock_apply_discount.return_value = 850.0
    result = calculate_package_discount(1000.0, "maternity")
    mock_apply_discount.assert_called_once_with(1000.0, 15, "maternity")
    assert result == 850.0

@patch('billing.apply_discount')
def test_calculate_package_discount_cardiac_care(mock_apply_discount):
    mock_apply_discount.return_value = 900.0
    result = calculate_package_discount(1000.0, "cardiac_care")
    mock_apply_discount.assert_called_once_with(1000.0, 10, "cardiac_care")
    assert result == 900.0

@patch('billing.apply_discount')
def test_calculate_package_discount_cancer_care(mock_apply_discount):
    mock_apply_discount.return_value = 800.0
    result = calculate_package_discount(1000.0, "cancer_care")
    mock_apply_discount.assert_called_once_with(1000.0, 20, "cancer_care")
    assert result == 800.0

@patch('billing.apply_discount')
def test_calculate_package_discount_wellness(mock_apply_discount):
    mock_apply_discount.return_value = 950.0
    result = calculate_package_discount(1000.0, "wellness")
    mock_apply_discount.assert_called_once_with(1000.0, 5, "wellness")
    assert result == 950.0

def test_calculate_package_discount_invalid_package():
    result = calculate_package_discount(1000.0, "unknown_package")
    assert result is None

def test_calculate_package_discount_empty_package():
    result = calculate_package_discount(1000.0, "")
    assert result is None

@patch('billing.apply_discount')
def test_calculate_package_discount_zero_bill(mock_apply_discount):
    mock_apply_discount.return_value = 0.0
    result = calculate_package_discount(0.0, "wellness")
    mock_apply_discount.assert_called_once_with(0.0, 5, "wellness")
    assert result == 0.0

@patch('billing.apply_discount')
def test_calculate_package_discount_negative_bill(mock_apply_discount):
    mock_apply_discount.return_value = -115.0
    result = calculate_package_discount(-100.0, "maternity")
    mock_apply_discount.assert_called_once_with(-100.0, 15, "maternity")
    assert result == -115.0
