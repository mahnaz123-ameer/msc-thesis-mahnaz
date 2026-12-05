import pytest
from unittest.mock import patch
from inventory import get_available_stock

@patch('inventory.get_total_reserved')
@patch('inventory.get_total_stock')
def test_normal_case(mock_get_total_stock, mock_get_total_reserved):
    mock_get_total_stock.return_value = 10
    mock_get_total_reserved.return_value = 3
    
    inventory = {"P1": 10}
    reservations = [{"product_id": "P1", "quantity": 3}]
    
    result = get_available_stock(inventory, reservations, "P1")
    
    assert result == 7
    mock_get_total_stock.assert_called_once_with(inventory, "P1")
    mock_get_total_reserved.assert_called_once_with(reservations, "P1")

@patch('inventory.get_total_reserved')
@patch('inventory.get_total_stock')
def test_edge_case_reservations_exceed_stock(mock_get_total_stock, mock_get_total_reserved):
    mock_get_total_stock.return_value = 5
    mock_get_total_reserved.return_value = 8
    
    inventory = {"P1": 5}
    reservations = [{"product_id": "P1", "quantity": 8}]
    
    result = get_available_stock(inventory, reservations, "P1")
    
    # Should not return negative stock, minimum is 0
    assert result == 0

@patch('inventory.get_total_reserved')
@patch('inventory.get_total_stock')
def test_edge_case_zero_stock_and_reservations(mock_get_total_stock, mock_get_total_reserved):
    mock_get_total_stock.return_value = 0
    mock_get_total_reserved.return_value = 0
    
    inventory = {}
    reservations = []
    
    result = get_available_stock(inventory, reservations, "UNKNOWN")
    
    assert result == 0

@patch('inventory.get_total_reserved')
@patch('inventory.get_total_stock')
def test_invalid_inputs_none_values(mock_get_total_stock, mock_get_total_reserved):
    mock_get_total_stock.return_value = 0
    mock_get_total_reserved.return_value = 0
    
    result = get_available_stock(None, None, None)
    
    assert result == 0
    mock_get_total_stock.assert_called_once_with(None, None)
    mock_get_total_reserved.assert_called_once_with(None, None)
