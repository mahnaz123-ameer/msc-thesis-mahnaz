from transactions import calculate_monthly_spending
import json
import pytest


def test_calculate_monthly_spending_01_normal_example():
    result = calculate_monthly_spending(history={'ACC001': [{'amount': 1000, 'type': 'withdrawal'}]}, account_id='ACC001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1000'

def test_calculate_monthly_spending_02_empty_history():
    result = calculate_monthly_spending(history={}, account_id='ACC001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_monthly_spending_03_none_input_history():
    with pytest.raises(AttributeError):
        calculate_monthly_spending(history=None, account_id='ACC001')

def test_calculate_monthly_spending_04_unmatched_key_history():
    result = calculate_monthly_spending(history={'__edge__': 1}, account_id='ACC001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_monthly_spending_05_empty_string_account_id():
    result = calculate_monthly_spending(history={'ACC001': [{'amount': 1000, 'type': 'withdrawal'}]}, account_id='')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_monthly_spending_06_missing_value_account_id():
    result = calculate_monthly_spending(history={'ACC001': [{'amount': 1000, 'type': 'withdrawal'}]}, account_id='__missing__')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_monthly_spending_07_none_input_account_id():
    result = calculate_monthly_spending(history={'ACC001': [{'amount': 1000, 'type': 'withdrawal'}]}, account_id=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_monthly_spending_08_alternate_value_account_id():
    result = calculate_monthly_spending(history={'ACC001': [{'amount': 1000, 'type': 'withdrawal'}]}, account_id='ACC001_edge')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_monthly_spending_09_combined_boundary_inputs():
    result = calculate_monthly_spending(history={}, account_id='__missing__')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_monthly_spending_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        calculate_monthly_spending(history=None, account_id='ACC001_edge')
