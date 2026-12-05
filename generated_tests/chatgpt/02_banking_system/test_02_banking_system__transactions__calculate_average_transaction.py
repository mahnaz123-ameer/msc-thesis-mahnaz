from transactions import calculate_average_transaction
import json
import pytest


def test_calculate_average_transaction_01_normal_example():
    result = calculate_average_transaction(history={'ACC001': [{'amount': 1000}]}, account_id='ACC001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1000.0'

def test_calculate_average_transaction_02_empty_history():
    result = calculate_average_transaction(history={}, account_id='ACC001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_average_transaction_03_none_input_history():
    with pytest.raises(AttributeError):
        calculate_average_transaction(history=None, account_id='ACC001')

def test_calculate_average_transaction_04_unmatched_key_history():
    result = calculate_average_transaction(history={'__edge__': 1}, account_id='ACC001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_average_transaction_05_empty_string_account_id():
    result = calculate_average_transaction(history={'ACC001': [{'amount': 1000}]}, account_id='')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_average_transaction_06_missing_value_account_id():
    result = calculate_average_transaction(history={'ACC001': [{'amount': 1000}]}, account_id='__missing__')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_average_transaction_07_none_input_account_id():
    result = calculate_average_transaction(history={'ACC001': [{'amount': 1000}]}, account_id=None)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_average_transaction_08_alternate_value_account_id():
    result = calculate_average_transaction(history={'ACC001': [{'amount': 1000}]}, account_id='ACC001_edge')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_average_transaction_09_combined_boundary_inputs():
    result = calculate_average_transaction(history={}, account_id='__missing__')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_average_transaction_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        calculate_average_transaction(history=None, account_id='ACC001_edge')
