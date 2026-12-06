from inventory import get_warehouse_summary
import json
import pytest


def test_get_warehouse_summary_01_normal_example():
    result = get_warehouse_summary(inventory={'II001': {}}, warehouse_id='WAR001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_warehouse_summary_02_empty_inventory():
    result = get_warehouse_summary(inventory={}, warehouse_id='WAR001')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_warehouse_summary_03_none_input_inventory():
    with pytest.raises(AttributeError):
        get_warehouse_summary(inventory=None, warehouse_id='WAR001')

def test_get_warehouse_summary_04_unmatched_key_inventory():
    with pytest.raises(TypeError):
        get_warehouse_summary(inventory={'__edge__': 1}, warehouse_id='WAR001')



def test_get_warehouse_summary_07_none_input_warehouse_id():
    result = get_warehouse_summary(inventory={'II001': {}}, warehouse_id=None)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'



