from cards import redeem_reward_points
import json
import pytest


def test_redeem_reward_points_01_normal_example():
    result = redeem_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='CAR001', points=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2.5'

def test_redeem_reward_points_02_empty_cards():
    result = redeem_reward_points(cards={}, card_id='CAR001', points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_redeem_reward_points_03_none_input_cards():
    with pytest.raises(TypeError):
        redeem_reward_points(cards=None, card_id='CAR001', points=10)

def test_redeem_reward_points_04_unmatched_key_cards():
    result = redeem_reward_points(cards={'__edge__': 1}, card_id='CAR001', points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_redeem_reward_points_05_empty_string_card_id():
    result = redeem_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='', points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_redeem_reward_points_06_missing_value_card_id():
    result = redeem_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='__missing__', points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_redeem_reward_points_07_none_input_card_id():
    result = redeem_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id=None, points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_redeem_reward_points_08_alternate_value_card_id():
    result = redeem_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='CAR001_edge', points=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_redeem_reward_points_09_zero_points():
    result = redeem_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='CAR001', points=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_redeem_reward_points_10_one_points():
    result = redeem_reward_points(cards={'CAR001': {'reward_points': 10}}, card_id='CAR001', points=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.25'
