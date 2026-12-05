import pytest
from unittest.mock import patch
from lab import has_critical_results

# We need to mock 'lab.get_abnormal_results' because the function under test
# calls get_abnormal_results internally, and it may not be defined in lab.py
# or we want to isolate the unit test for has_critical_results.

@patch('lab.get_abnormal_results')
def test_critical_result_present(mock_get_abnormal):
    # Setup mock to return a list containing a critical test
    mock_get_abnormal.return_value = ['glucose_high', 'potassium_low']
    
    lab_orders = {}
    order_id = 'ORD123'
    critical_tests = ['potassium_low', 'sodium_low']
    
    result = has_critical_results(lab_orders, order_id, critical_tests)
    
    assert result is True
    mock_get_abnormal.assert_called_once_with(lab_orders, order_id)

@patch('lab.get_abnormal_results')
def test_no_critical_results_present(mock_get_abnormal):
    # Setup mock to return abnormal results that do not overlap with critical tests
    mock_get_abnormal.return_value = ['cholesterol_high']
    
    lab_orders = {}
    order_id = 'ORD123'
    critical_tests = ['potassium_low', 'sodium_low']
    
    result = has_critical_results(lab_orders, order_id, critical_tests)
    
    assert result is False
    mock_get_abnormal.assert_called_once_with(lab_orders, order_id)

@patch('lab.get_abnormal_results')
def test_empty_abnormal_results(mock_get_abnormal):
    # Setup mock to return no abnormal results
    mock_get_abnormal.return_value = []
    
    lab_orders = {}
    order_id = 'ORD123'
    critical_tests = ['potassium_low', 'sodium_low']
    
    result = has_critical_results(lab_orders, order_id, critical_tests)
    
    assert result is False

@patch('lab.get_abnormal_results')
def test_empty_critical_tests(mock_get_abnormal):
    # Setup mock to return abnormal results, but critical tests list is empty
    mock_get_abnormal.return_value = ['potassium_low']
    
    lab_orders = {}
    order_id = 'ORD123'
    critical_tests = []
    
    result = has_critical_results(lab_orders, order_id, critical_tests)
    
    assert result is False

@patch('lab.get_abnormal_results')
def test_invalid_inputs_type(mock_get_abnormal):
    # If get_abnormal_results handles or raises on invalid input types, or if any() handles iterables
    mock_get_abnormal.return_value = None
    
    lab_orders = None
    order_id = None
    critical_tests = None
    
    # Passing None to 'any()' will raise a TypeError because None is not iterable
    with pytest.raises(TypeError):
        has_critical_results(lab_orders, order_id, critical_tests)
