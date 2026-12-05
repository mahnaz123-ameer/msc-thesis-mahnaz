from rider import search_rider
import json
import pytest


def test_search_rider_01_normal_example():
    result = search_rider(riders={'RID001': {'phone': '01700000000'}}, phone='01700000000')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"RID001"'

def test_search_rider_02_empty_riders():
    result = search_rider(riders={}, phone='01700000000')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_search_rider_03_none_input_riders():
    with pytest.raises(AttributeError):
        search_rider(riders=None, phone='01700000000')

def test_search_rider_04_unmatched_key_riders():
    with pytest.raises(TypeError):
        search_rider(riders={'__edge__': 1}, phone='01700000000')

def test_search_rider_05_empty_string_phone():
    result = search_rider(riders={'RID001': {'phone': '01700000000'}}, phone='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_search_rider_06_missing_value_phone():
    result = search_rider(riders={'RID001': {'phone': '01700000000'}}, phone='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_search_rider_07_none_input_phone():
    result = search_rider(riders={'RID001': {'phone': '01700000000'}}, phone=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_search_rider_08_alternate_value_phone():
    result = search_rider(riders={'RID001': {'phone': '01700000000'}}, phone='01700000000_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_search_rider_09_combined_boundary_inputs():
    result = search_rider(riders={}, phone='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_search_rider_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        search_rider(riders=None, phone='01700000000_edge')
