from doctor import get_doctors_by_specialization
import json
import pytest


def test_get_doctors_by_specialization_01_normal_example():
    result = get_doctors_by_specialization(doctors={'DOC001': {'active': True, 'specialization': 'sample'}}, specialization='sample')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"DOC001": {"active": true, "specialization": "sample"}}'

def test_get_doctors_by_specialization_02_empty_doctors():
    result = get_doctors_by_specialization(doctors={}, specialization='sample')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctors_by_specialization_03_none_input_doctors():
    with pytest.raises(AttributeError):
        get_doctors_by_specialization(doctors=None, specialization='sample')

def test_get_doctors_by_specialization_04_unmatched_key_doctors():
    with pytest.raises(TypeError):
        get_doctors_by_specialization(doctors={'__edge__': 1}, specialization='sample')

def test_get_doctors_by_specialization_05_empty_string_specialization():
    result = get_doctors_by_specialization(doctors={'DOC001': {'active': True, 'specialization': 'sample'}}, specialization='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctors_by_specialization_06_missing_value_specialization():
    result = get_doctors_by_specialization(doctors={'DOC001': {'active': True, 'specialization': 'sample'}}, specialization='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctors_by_specialization_07_none_input_specialization():
    with pytest.raises(AttributeError):
        get_doctors_by_specialization(doctors={'DOC001': {'active': True, 'specialization': 'sample'}}, specialization=None)

def test_get_doctors_by_specialization_08_alternate_value_specialization():
    result = get_doctors_by_specialization(doctors={'DOC001': {'active': True, 'specialization': 'sample'}}, specialization='sample_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctors_by_specialization_09_combined_boundary_inputs():
    result = get_doctors_by_specialization(doctors={}, specialization='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_doctors_by_specialization_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_doctors_by_specialization(doctors=None, specialization='sample_edge')
