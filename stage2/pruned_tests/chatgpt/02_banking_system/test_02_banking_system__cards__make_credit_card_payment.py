from cards import make_credit_card_payment
import json
import pytest


def test_make_credit_card_payment_01_normal_example():
    result = make_credit_card_payment(cards={'CAR001': {'outstanding': 10, 'type': 'credit'}}, card_id='CAR001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_make_credit_card_payment_02_empty_cards():
    result = make_credit_card_payment(cards={}, card_id='CAR001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_make_credit_card_payment_03_none_input_cards():
    with pytest.raises(TypeError):
        make_credit_card_payment(cards=None, card_id='CAR001', amount=1000)

def test_make_credit_card_payment_04_unmatched_key_cards():
    result = make_credit_card_payment(cards={'__edge__': 1}, card_id='CAR001', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_make_credit_card_payment_05_empty_string_card_id():
    result = make_credit_card_payment(cards={'CAR001': {'outstanding': 10, 'type': 'credit'}}, card_id='', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_make_credit_card_payment_06_missing_value_card_id():
    result = make_credit_card_payment(cards={'CAR001': {'outstanding': 10, 'type': 'credit'}}, card_id='__missing__', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_make_credit_card_payment_07_none_input_card_id():
    result = make_credit_card_payment(cards={'CAR001': {'outstanding': 10, 'type': 'credit'}}, card_id=None, amount=1000)
    assert type(result).__name__ == 'tuple'

def test_make_credit_card_payment_08_alternate_value_card_id():
    result = make_credit_card_payment(cards={'CAR001': {'outstanding': 10, 'type': 'credit'}}, card_id='CAR001_edge', amount=1000)
    assert type(result).__name__ == 'tuple'

def test_make_credit_card_payment_09_zero_amount():
    result = make_credit_card_payment(cards={'CAR001': {'outstanding': 10, 'type': 'credit'}}, card_id='CAR001', amount=0)
    assert type(result).__name__ == 'tuple'

def test_make_credit_card_payment_10_one_amount():
    result = make_credit_card_payment(cards={'CAR001': {'outstanding': 10, 'type': 'credit'}}, card_id='CAR001', amount=1)
    assert type(result).__name__ == 'tuple'
