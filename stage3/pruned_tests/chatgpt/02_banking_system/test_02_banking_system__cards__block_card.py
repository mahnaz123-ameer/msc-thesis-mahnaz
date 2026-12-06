from cards import block_card
import json
import pytest


def test_block_card_01_normal_example():
    result = block_card(cards={'CAR001': {'blocked': False}}, card_id='CAR001')
    assert type(result).__name__ == 'tuple'

def test_block_card_02_empty_cards():
    result = block_card(cards={}, card_id='CAR001')
    assert type(result).__name__ == 'tuple'

def test_block_card_03_none_input_cards():
    with pytest.raises(TypeError):
        block_card(cards=None, card_id='CAR001')

def test_block_card_04_unmatched_key_cards():
    result = block_card(cards={'__edge__': 1}, card_id='CAR001')
    assert type(result).__name__ == 'tuple'

def test_block_card_05_empty_string_card_id():
    result = block_card(cards={'CAR001': {'blocked': False}}, card_id='')
    assert type(result).__name__ == 'tuple'


def test_block_card_07_none_input_card_id():
    result = block_card(cards={'CAR001': {'blocked': False}}, card_id=None)
    assert type(result).__name__ == 'tuple'


def test_block_card_09_reason():
    result = block_card(cards={'CAR001': {'blocked': False}}, card_id='CAR001', reason='Requested by user')
    assert type(result).__name__ == 'tuple'

