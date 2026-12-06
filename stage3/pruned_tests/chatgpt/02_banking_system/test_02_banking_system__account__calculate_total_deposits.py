from account import calculate_total_deposits
import json
import pytest


def test_calculate_total_deposits_01_normal_example():
    result = calculate_total_deposits(accounts={'ACC001': {'balance': 5000, 'active': True}})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5000'

def test_calculate_total_deposits_02_empty_accounts():
    result = calculate_total_deposits(accounts={})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_total_deposits_03_none_input_accounts():
    with pytest.raises(AttributeError):
        calculate_total_deposits(accounts=None)

def test_calculate_total_deposits_04_unmatched_key_accounts():
    with pytest.raises(TypeError):
        calculate_total_deposits(accounts={'__edge__': 1})






