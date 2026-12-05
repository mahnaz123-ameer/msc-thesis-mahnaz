from medicine import get_medicines_by_category
import json
import pytest


def test_get_medicines_by_category_01_normal_example():
    result = get_medicines_by_category(inventory={'II001': {'category': 'general'}}, category='general')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"category": "general"}}'

def test_get_medicines_by_category_02_empty_inventory():
    result = get_medicines_by_category(inventory={}, category='general')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_medicines_by_category_03_none_input_inventory():
    with pytest.raises(AttributeError):
        get_medicines_by_category(inventory=None, category='general')

def test_get_medicines_by_category_04_unmatched_key_inventory():
    with pytest.raises(TypeError):
        get_medicines_by_category(inventory={'__edge__': 1}, category='general')

def test_get_medicines_by_category_05_empty_string_category():
    result = get_medicines_by_category(inventory={'II001': {'category': 'general'}}, category='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_medicines_by_category_06_missing_value_category():
    result = get_medicines_by_category(inventory={'II001': {'category': 'general'}}, category='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_medicines_by_category_07_none_input_category():
    with pytest.raises(AttributeError):
        get_medicines_by_category(inventory={'II001': {'category': 'general'}}, category=None)

def test_get_medicines_by_category_08_alternate_value_category():
    result = get_medicines_by_category(inventory={'II001': {'category': 'general'}}, category='general_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_medicines_by_category_09_combined_boundary_inputs():
    result = get_medicines_by_category(inventory={}, category='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_medicines_by_category_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_medicines_by_category(inventory=None, category='general_edge')
