import pytest
from unittest.mock import patch
from inventory import calculate_stock_value


@patch("inventory.get_total_stock")
def test_calculate_stock_value_normal(mock_get_total_stock):
    # Test normal calculation with integer stock and float cost
    mock_get_total_stock.return_value = 15
    result = calculate_stock_value("dummy_inventory", "P123", 10.5)
    
    mock_get_total_stock.assert_called_once_with("dummy_inventory", "P123")
    assert result == 157.5


@patch("inventory.get_total_stock")
def test_calculate_stock_value_rounding(mock_get_total_stock):
    # Test rounding to 2 decimal places
    mock_get_total_stock.return_value = 3
    result = calculate_stock_value("dummy_inventory", "P123", 0.333)
    
    # 3 * 0.333 = 0.999 -> rounds to 1.0
    assert result == 1.00


@patch("inventory.get_total_stock")
def test_calculate_stock_value_zero_stock(mock_get_total_stock):
    # Test when stock is zero
    mock_get_total_stock.return_value = 0
    result = calculate_stock_value("dummy_inventory", "P123", 50.0)
    
    assert result == 0.0


@patch("inventory.get_total_stock")
def test_calculate_stock_value_zero_cost(mock_get_total_stock):
    # Test when unit cost is zero
    mock_get_total_stock.return_value = 100
    result = calculate_stock_value("dummy_inventory", "P123", 0.0)
    
    assert result == 0.0


@patch("inventory.get_total_stock")
def test_calculate_stock_value_negative_stock(mock_get_total_stock):
    # Edge case: negative stock (e.g., oversold items)
    mock_get_total_stock.return_value = -5
    result = calculate_stock_value("dummy_inventory", "P123", 12.0)
    
    assert result == -60.0


@patch("inventory.get_total_stock")
def test_calculate_stock_value_negative_cost(mock_get_total_stock):
    # Edge case: negative unit cost (e.g., refunds, accounting adjustments)
    mock_get_total_stock.return_value = 10
    result = calculate_stock_value("dummy_inventory", "P123", -15.5)
    
    assert result == -155.0


@patch("inventory.get_total_stock")
def test_calculate_stock_value_invalid_types(mock_get_total_stock):
    # Invalid input: non-numeric unit_cost should raise TypeError when multiplied
    mock_get_total_stock.return_value = 10
    with pytest.raises(TypeError):
        calculate_stock_value("dummy_inventory", "P123", "invalid_cost")
