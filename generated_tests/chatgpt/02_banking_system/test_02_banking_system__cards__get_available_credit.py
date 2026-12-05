from cards import get_available_credit
import json
import pytest


def test_get_available_credit_01_normal_example():
    result = get_available_credit(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='CAR001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_get_available_credit_02_empty_cards():
    result = get_available_credit(cards={}, card_id='CAR001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_available_credit_03_none_input_cards():
    with pytest.raises(TypeError):
        get_available_credit(cards=None, card_id='CAR001')

def test_get_available_credit_04_unmatched_key_cards():
    result = get_available_credit(cards={'__edge__': 1}, card_id='CAR001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_available_credit_05_empty_string_card_id():
    result = get_available_credit(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_available_credit_06_missing_value_card_id():
    result = get_available_credit(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_available_credit_07_none_input_card_id():
    result = get_available_credit(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_available_credit_08_alternate_value_card_id():
    result = get_available_credit(cards={'CAR001': {'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='CAR001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_available_credit_09_combined_boundary_inputs():
    result = get_available_credit(cards={}, card_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_available_credit_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        get_available_credit(cards=None, card_id='CAR001_edge')
