from cards import add_reward_points
import json
import pytest


def test_add_reward_points_01_normal_example():
    result = add_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='CAR001', spend_amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_reward_points_02_empty_cards():
    result = add_reward_points(cards={}, card_id='CAR001', spend_amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_reward_points_03_none_input_cards():
    with pytest.raises(TypeError):
        add_reward_points(cards=None, card_id='CAR001', spend_amount=1000)

def test_add_reward_points_04_unmatched_key_cards():
    result = add_reward_points(cards={'__edge__': 1}, card_id='CAR001', spend_amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_reward_points_05_empty_string_card_id():
    result = add_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='', spend_amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_reward_points_06_missing_value_card_id():
    result = add_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='__missing__', spend_amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_reward_points_07_none_input_card_id():
    result = add_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id=None, spend_amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_reward_points_08_alternate_value_card_id():
    result = add_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='CAR001_edge', spend_amount=1000)
    assert type(result).__name__ == 'tuple'

def test_add_reward_points_09_zero_spend_amount():
    result = add_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='CAR001', spend_amount=0)
    assert type(result).__name__ == 'tuple'

def test_add_reward_points_10_one_spend_amount():
    result = add_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='CAR001', spend_amount=1)
    assert type(result).__name__ == 'tuple'
