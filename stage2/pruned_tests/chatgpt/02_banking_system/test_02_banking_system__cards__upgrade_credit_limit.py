from cards import upgrade_credit_limit
import json
import pytest


def test_upgrade_credit_limit_01_normal_example():
    result = upgrade_credit_limit(cards={'CAR001': {'credit_limit': 10, 'type': 'credit'}}, card_id='CAR001', new_limit=10)
    assert type(result).__name__ == 'tuple'

def test_upgrade_credit_limit_02_empty_cards():
    result = upgrade_credit_limit(cards={}, card_id='CAR001', new_limit=10)
    assert type(result).__name__ == 'tuple'

def test_upgrade_credit_limit_03_none_input_cards():
    with pytest.raises(TypeError):
        upgrade_credit_limit(cards=None, card_id='CAR001', new_limit=10)

def test_upgrade_credit_limit_04_unmatched_key_cards():
    result = upgrade_credit_limit(cards={'__edge__': 1}, card_id='CAR001', new_limit=10)
    assert type(result).__name__ == 'tuple'

def test_upgrade_credit_limit_05_empty_string_card_id():
    result = upgrade_credit_limit(cards={'CAR001': {'credit_limit': 10, 'type': 'credit'}}, card_id='', new_limit=10)
    assert type(result).__name__ == 'tuple'

def test_upgrade_credit_limit_06_missing_value_card_id():
    result = upgrade_credit_limit(cards={'CAR001': {'credit_limit': 10, 'type': 'credit'}}, card_id='__missing__', new_limit=10)
    assert type(result).__name__ == 'tuple'

def test_upgrade_credit_limit_07_none_input_card_id():
    result = upgrade_credit_limit(cards={'CAR001': {'credit_limit': 10, 'type': 'credit'}}, card_id=None, new_limit=10)
    assert type(result).__name__ == 'tuple'

def test_upgrade_credit_limit_08_alternate_value_card_id():
    result = upgrade_credit_limit(cards={'CAR001': {'credit_limit': 10, 'type': 'credit'}}, card_id='CAR001_edge', new_limit=10)
    assert type(result).__name__ == 'tuple'

def test_upgrade_credit_limit_09_zero_new_limit():
    result = upgrade_credit_limit(cards={'CAR001': {'credit_limit': 10, 'type': 'credit'}}, card_id='CAR001', new_limit=0)
    assert type(result).__name__ == 'tuple'

def test_upgrade_credit_limit_10_one_new_limit():
    result = upgrade_credit_limit(cards={'CAR001': {'credit_limit': 10, 'type': 'credit'}}, card_id='CAR001', new_limit=1)
    assert type(result).__name__ == 'tuple'
