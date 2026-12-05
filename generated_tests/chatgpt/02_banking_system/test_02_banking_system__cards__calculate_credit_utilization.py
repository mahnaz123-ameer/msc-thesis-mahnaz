from cards import calculate_credit_utilization
import json
import pytest


def test_calculate_credit_utilization_01_normal_example():
    result = calculate_credit_utilization(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='CAR001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100.0'

def test_calculate_credit_utilization_02_empty_cards():
    result = calculate_credit_utilization(cards={}, card_id='CAR001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_credit_utilization_03_none_input_cards():
    with pytest.raises(TypeError):
        calculate_credit_utilization(cards=None, card_id='CAR001')

def test_calculate_credit_utilization_04_unmatched_key_cards():
    result = calculate_credit_utilization(cards={'__edge__': 1}, card_id='CAR001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_credit_utilization_05_empty_string_card_id():
    result = calculate_credit_utilization(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_credit_utilization_06_missing_value_card_id():
    result = calculate_credit_utilization(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_credit_utilization_07_none_input_card_id():
    result = calculate_credit_utilization(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_credit_utilization_08_alternate_value_card_id():
    result = calculate_credit_utilization(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='CAR001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_credit_utilization_09_combined_boundary_inputs():
    result = calculate_credit_utilization(cards={}, card_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_credit_utilization_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        calculate_credit_utilization(cards=None, card_id='CAR001_edge')
