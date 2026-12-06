from medicine import search_medicine_by_name
import json
import pytest


def test_search_medicine_by_name_01_normal_example():
    result = search_medicine_by_name(inventory={'II001': {'name': 'Alice'}}, keyword='alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"II001": {"name": "Alice"}}'

def test_search_medicine_by_name_02_empty_inventory():
    result = search_medicine_by_name(inventory={}, keyword='alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_medicine_by_name_03_none_input_inventory():
    with pytest.raises(AttributeError):
        search_medicine_by_name(inventory=None, keyword='alice')

def test_search_medicine_by_name_04_unmatched_key_inventory():
    with pytest.raises(TypeError):
        search_medicine_by_name(inventory={'__edge__': 1}, keyword='alice')



def test_search_medicine_by_name_07_none_input_keyword():
    with pytest.raises(AttributeError):
        search_medicine_by_name(inventory={'II001': {'name': 'Alice'}}, keyword=None)



