from doctor import search_doctor_by_name
import json
import pytest


def test_search_doctor_by_name_01_normal_example():
    result = search_doctor_by_name(doctors={'DOC001': {'name': 'Alice'}}, keyword='alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"DOC001": {"name": "Alice"}}'

def test_search_doctor_by_name_02_empty_doctors():
    result = search_doctor_by_name(doctors={}, keyword='alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_doctor_by_name_03_none_input_doctors():
    with pytest.raises(AttributeError):
        search_doctor_by_name(doctors=None, keyword='alice')

def test_search_doctor_by_name_04_unmatched_key_doctors():
    with pytest.raises(TypeError):
        search_doctor_by_name(doctors={'__edge__': 1}, keyword='alice')

def test_search_doctor_by_name_05_empty_string_keyword():
    result = search_doctor_by_name(doctors={'DOC001': {'name': 'Alice'}}, keyword='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"DOC001": {"name": "Alice"}}'

def test_search_doctor_by_name_06_missing_value_keyword():
    result = search_doctor_by_name(doctors={'DOC001': {'name': 'Alice'}}, keyword='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_doctor_by_name_07_none_input_keyword():
    with pytest.raises(AttributeError):
        search_doctor_by_name(doctors={'DOC001': {'name': 'Alice'}}, keyword=None)

def test_search_doctor_by_name_08_alternate_value_keyword():
    result = search_doctor_by_name(doctors={'DOC001': {'name': 'Alice'}}, keyword='alice_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_doctor_by_name_09_combined_boundary_inputs():
    result = search_doctor_by_name(doctors={}, keyword='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_doctor_by_name_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        search_doctor_by_name(doctors=None, keyword='alice_edge')
