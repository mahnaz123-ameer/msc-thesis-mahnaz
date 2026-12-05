from cards import charge_to_credit_card
import json
import pytest


def test_charge_to_credit_card_01_normal_example():
    result = charge_to_credit_card(cards={'CAR001': {'blocked': False, 'active': True, 'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='CAR001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_charge_to_credit_card_02_empty_cards():
    result = charge_to_credit_card(cards={}, card_id='CAR001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_charge_to_credit_card_03_none_input_cards():
    with pytest.raises(TypeError):
        charge_to_credit_card(cards=None, card_id='CAR001', amount=1000)

def test_charge_to_credit_card_04_unmatched_key_cards():
    result = charge_to_credit_card(cards={'__edge__': 1}, card_id='CAR001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_charge_to_credit_card_05_empty_string_card_id():
    result = charge_to_credit_card(cards={'CAR001': {'blocked': False, 'active': True, 'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_charge_to_credit_card_06_missing_value_card_id():
    result = charge_to_credit_card(cards={'CAR001': {'blocked': False, 'active': True, 'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_charge_to_credit_card_07_none_input_card_id():
    result = charge_to_credit_card(cards={'CAR001': {'blocked': False, 'active': True, 'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'

def test_charge_to_credit_card_08_alternate_value_card_id():
    result = charge_to_credit_card(cards={'CAR001': {'blocked': False, 'active': True, 'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='CAR001_edge', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_charge_to_credit_card_09_zero_amount():
    result = charge_to_credit_card(cards={'CAR001': {'blocked': False, 'active': True, 'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='CAR001', amount=0)
    assert type(result).__name__ == 'tuple'

def test_charge_to_credit_card_10_one_amount():
    result = charge_to_credit_card(cards={'CAR001': {'blocked': False, 'active': True, 'type': 'credit', 'credit_limit': 10, 'outstanding': 10}}, card_id='CAR001', amount=1)
    assert type(result).__name__ == 'tuple'
