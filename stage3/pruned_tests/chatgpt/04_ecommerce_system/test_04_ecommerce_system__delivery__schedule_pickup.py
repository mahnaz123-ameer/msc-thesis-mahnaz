from delivery import schedule_pickup
import json
import pytest


def test_schedule_pickup_01_normal_example():
    result = schedule_pickup(pickups={}, pickup_id='PIC001', seller_id='SEL001', pickup_date='2026-01-15', items_count=3)
    assert type(result).__name__ == 'tuple'

def test_schedule_pickup_02_none_input_pickups():
    with pytest.raises(TypeError):
        schedule_pickup(pickups=None, pickup_id='PIC001', seller_id='SEL001', pickup_date='2026-01-15', items_count=3)

def test_schedule_pickup_03_unmatched_key_pickups():
    result = schedule_pickup(pickups={'__edge__': 1}, pickup_id='PIC001', seller_id='SEL001', pickup_date='2026-01-15', items_count=3)
    assert type(result).__name__ == 'tuple'



def test_schedule_pickup_06_none_input_pickup_id():
    result = schedule_pickup(pickups={}, pickup_id=None, seller_id='SEL001', pickup_date='2026-01-15', items_count=3)
    assert type(result).__name__ == 'tuple'




def test_schedule_pickup_10_none_input_seller_id():
    result = schedule_pickup(pickups={}, pickup_id='PIC001', seller_id=None, pickup_date='2026-01-15', items_count=3)
    assert type(result).__name__ == 'tuple'
