from seller import get_verified_sellers
import json
import pytest


def test_get_verified_sellers_01_normal_example():
    result = get_verified_sellers(sellers={'SEL001': {'verified': True, 'active': True}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"SEL001": {"verified": true, "active": true}}'

def test_get_verified_sellers_02_empty_sellers():
    result = get_verified_sellers(sellers={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_verified_sellers_03_none_input_sellers():
    with pytest.raises(AttributeError):
        get_verified_sellers(sellers=None)

def test_get_verified_sellers_04_unmatched_key_sellers():
    with pytest.raises(TypeError):
        get_verified_sellers(sellers={'__edge__': 1})

def test_get_verified_sellers_additional_05_alternate_mapping_sellers():
    with pytest.raises(TypeError):
        get_verified_sellers(sellers={'__case_0__': 0})

def test_get_verified_sellers_additional_06_alternate_mapping_sellers():
    with pytest.raises(TypeError):
        get_verified_sellers(sellers={'__case_1__': 1})

def test_get_verified_sellers_additional_07_alternate_mapping_sellers():
    with pytest.raises(TypeError):
        get_verified_sellers(sellers={'__case_2__': 2})

def test_get_verified_sellers_additional_08_alternate_mapping_sellers():
    with pytest.raises(TypeError):
        get_verified_sellers(sellers={'__case_3__': 3})

def test_get_verified_sellers_additional_09_alternate_mapping_sellers():
    with pytest.raises(TypeError):
        get_verified_sellers(sellers={'__case_4__': 4})

def test_get_verified_sellers_additional_10_alternate_mapping_sellers():
    with pytest.raises(TypeError):
        get_verified_sellers(sellers={'__case_5__': 5})
