from medicine import get_expired_medicines
import json
import pytest


def test_get_expired_medicines_01_normal_example():
    result = get_expired_medicines(inventory={'II001': {'expiry_date': 10}}, today=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_expired_medicines_02_empty_inventory():
    result = get_expired_medicines(inventory={}, today=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_expired_medicines_03_none_input_inventory():
    with pytest.raises(AttributeError):
        get_expired_medicines(inventory=None, today=10)

def test_get_expired_medicines_04_unmatched_key_inventory():
    with pytest.raises(TypeError):
        get_expired_medicines(inventory={'__edge__': 1}, today=10)

def test_get_expired_medicines_05_zero_today():
    result = get_expired_medicines(inventory={'II001': {'expiry_date': 10}}, today=0)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_expired_medicines_06_one_today():
    result = get_expired_medicines(inventory={'II001': {'expiry_date': 10}}, today=1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_expired_medicines_07_today():
    result = get_expired_medicines(inventory={'II001': {'expiry_date': 10}}, today=100)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"expiry_date": 10}}'

def test_get_expired_medicines_08_negative_today():
    result = get_expired_medicines(inventory={'II001': {'expiry_date': 10}}, today=-1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_expired_medicines_09_lower_boundary_today():
    result = get_expired_medicines(inventory={'II001': {'expiry_date': 10}}, today=9)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_expired_medicines_10_upper_boundary_today():
    result = get_expired_medicines(inventory={'II001': {'expiry_date': 10}}, today=11)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"expiry_date": 10}}'
