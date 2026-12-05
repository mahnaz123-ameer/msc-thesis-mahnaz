from seller import get_top_sellers
import json
import pytest


def test_get_top_sellers_01_normal_example():
    result = get_top_sellers(sellers={'SEL001': {'total_revenue': 10, 'active': True}})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["SEL001", 10]]'

def test_get_top_sellers_02_empty_sellers():
    result = get_top_sellers(sellers={})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_sellers_03_none_input_sellers():
    with pytest.raises(AttributeError):
        get_top_sellers(sellers=None)

def test_get_top_sellers_04_unmatched_key_sellers():
    with pytest.raises(TypeError):
        get_top_sellers(sellers={'__edge__': 1})

def test_get_top_sellers_05_top_n():
    result = get_top_sellers(sellers={'SEL001': {'total_revenue': 10, 'active': True}}, top_n=5)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["SEL001", 10]]'

def test_get_top_sellers_06_zero_top_n():
    result = get_top_sellers(sellers={'SEL001': {'total_revenue': 10, 'active': True}}, top_n=0)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_sellers_07_one_top_n():
    result = get_top_sellers(sellers={'SEL001': {'total_revenue': 10, 'active': True}}, top_n=1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["SEL001", 10]]'

def test_get_top_sellers_08_top_n():
    result = get_top_sellers(sellers={'SEL001': {'total_revenue': 10, 'active': True}}, top_n=100)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["SEL001", 10]]'

def test_get_top_sellers_09_negative_top_n():
    result = get_top_sellers(sellers={'SEL001': {'total_revenue': 10, 'active': True}}, top_n=-1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_sellers_10_lower_boundary_top_n():
    result = get_top_sellers(sellers={'SEL001': {'total_revenue': 10, 'active': True}}, top_n=9)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["SEL001", 10]]'
