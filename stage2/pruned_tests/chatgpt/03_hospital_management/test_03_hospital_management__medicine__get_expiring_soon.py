from medicine import get_expiring_soon
import json
import pytest


def test_get_expiring_soon_01_normal_example():
    result = get_expiring_soon(inventory={'II001': {'expiry_date': 10}}, today=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"expiry_date": 10}}'

def test_get_expiring_soon_02_empty_inventory():
    result = get_expiring_soon(inventory={}, today=10)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_expiring_soon_03_none_input_inventory():
    with pytest.raises(AttributeError):
        get_expiring_soon(inventory=None, today=10)

def test_get_expiring_soon_04_unmatched_key_inventory():
    with pytest.raises(TypeError):
        get_expiring_soon(inventory={'__edge__': 1}, today=10)

def test_get_expiring_soon_05_zero_today():
    result = get_expiring_soon(inventory={'II001': {'expiry_date': 10}}, today=0)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"expiry_date": 10}}'

def test_get_expiring_soon_06_one_today():
    result = get_expiring_soon(inventory={'II001': {'expiry_date': 10}}, today=1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"expiry_date": 10}}'

def test_get_expiring_soon_07_today():
    result = get_expiring_soon(inventory={'II001': {'expiry_date': 10}}, today=100)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"expiry_date": 10}}'

def test_get_expiring_soon_08_negative_today():
    result = get_expiring_soon(inventory={'II001': {'expiry_date': 10}}, today=-1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"expiry_date": 10}}'

def test_get_expiring_soon_09_lower_boundary_today():
    result = get_expiring_soon(inventory={'II001': {'expiry_date': 10}}, today=9)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"expiry_date": 10}}'

def test_get_expiring_soon_10_upper_boundary_today():
    result = get_expiring_soon(inventory={'II001': {'expiry_date': 10}}, today=11)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"expiry_date": 10}}'
