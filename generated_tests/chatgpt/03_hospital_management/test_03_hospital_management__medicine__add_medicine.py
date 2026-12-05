from medicine import add_medicine
import json
import pytest


def test_add_medicine_01_normal_example():
    result = add_medicine(inventory={}, med_id='MED001', name='Alice', category='general', stock=100, unit_price=250, expiry_date='2026-01-15')
    assert type(result).__name__ == 'tuple'

def test_add_medicine_02_none_input_inventory():
    with pytest.raises(TypeError):
        add_medicine(inventory=None, med_id='MED001', name='Alice', category='general', stock=100, unit_price=250, expiry_date='2026-01-15')

def test_add_medicine_03_unmatched_key_inventory():
    result = add_medicine(inventory={'__edge__': 1}, med_id='MED001', name='Alice', category='general', stock=100, unit_price=250, expiry_date='2026-01-15')
    assert type(result).__name__ == 'tuple'

def test_add_medicine_04_empty_string_med_id():
    result = add_medicine(inventory={}, med_id='', name='Alice', category='general', stock=100, unit_price=250, expiry_date='2026-01-15')
    assert type(result).__name__ == 'tuple'

def test_add_medicine_05_missing_value_med_id():
    result = add_medicine(inventory={}, med_id='__missing__', name='Alice', category='general', stock=100, unit_price=250, expiry_date='2026-01-15')
    assert type(result).__name__ == 'tuple'

def test_add_medicine_06_none_input_med_id():
    result = add_medicine(inventory={}, med_id=None, name='Alice', category='general', stock=100, unit_price=250, expiry_date='2026-01-15')
    assert type(result).__name__ == 'tuple'

def test_add_medicine_07_alternate_value_med_id():
    result = add_medicine(inventory={}, med_id='MED001_edge', name='Alice', category='general', stock=100, unit_price=250, expiry_date='2026-01-15')
    assert type(result).__name__ == 'tuple'

def test_add_medicine_08_empty_string_name():
    result = add_medicine(inventory={}, med_id='MED001', name='', category='general', stock=100, unit_price=250, expiry_date='2026-01-15')
    assert type(result).__name__ == 'tuple'

def test_add_medicine_09_missing_value_name():
    result = add_medicine(inventory={}, med_id='MED001', name='__missing__', category='general', stock=100, unit_price=250, expiry_date='2026-01-15')
    assert type(result).__name__ == 'tuple'

def test_add_medicine_10_none_input_name():
    result = add_medicine(inventory={}, med_id='MED001', name=None, category='general', stock=100, unit_price=250, expiry_date='2026-01-15')
    assert type(result).__name__ == 'tuple'
