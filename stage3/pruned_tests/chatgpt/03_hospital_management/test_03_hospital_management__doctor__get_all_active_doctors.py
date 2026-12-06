from doctor import get_all_active_doctors
import json
import pytest


def test_get_all_active_doctors_01_normal_example():
    result = get_all_active_doctors(doctors={'DOC001': {'active': True}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"DOC001": {"active": true}}'

def test_get_all_active_doctors_02_empty_doctors():
    result = get_all_active_doctors(doctors={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_all_active_doctors_03_none_input_doctors():
    with pytest.raises(AttributeError):
        get_all_active_doctors(doctors=None)

def test_get_all_active_doctors_04_unmatched_key_doctors():
    with pytest.raises(TypeError):
        get_all_active_doctors(doctors={'__edge__': 1})






