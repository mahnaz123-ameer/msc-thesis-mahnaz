from seller import calculate_seller_performance_score
import json
import pytest


def test_calculate_seller_performance_score_01_normal_example():
    result = calculate_seller_performance_score(sellers={'SEL001': {'rating': [10, 20, 10], 'total_sales': 10}}, seller_id='SEL001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '160.36'

def test_calculate_seller_performance_score_02_empty_sellers():
    result = calculate_seller_performance_score(sellers={}, seller_id='SEL001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_seller_performance_score_03_none_input_sellers():
    with pytest.raises(TypeError):
        calculate_seller_performance_score(sellers=None, seller_id='SEL001')

def test_calculate_seller_performance_score_04_unmatched_key_sellers():
    result = calculate_seller_performance_score(sellers={'__edge__': 1}, seller_id='SEL001')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_seller_performance_score_05_empty_string_seller_id():
    result = calculate_seller_performance_score(sellers={'SEL001': {'rating': [10, 20, 10], 'total_sales': 10}}, seller_id='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_seller_performance_score_06_missing_value_seller_id():
    result = calculate_seller_performance_score(sellers={'SEL001': {'rating': [10, 20, 10], 'total_sales': 10}}, seller_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_seller_performance_score_07_none_input_seller_id():
    result = calculate_seller_performance_score(sellers={'SEL001': {'rating': [10, 20, 10], 'total_sales': 10}}, seller_id=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_seller_performance_score_08_alternate_value_seller_id():
    result = calculate_seller_performance_score(sellers={'SEL001': {'rating': [10, 20, 10], 'total_sales': 10}}, seller_id='SEL001_edge')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_seller_performance_score_09_combined_boundary_inputs():
    result = calculate_seller_performance_score(sellers={}, seller_id='__missing__')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_seller_performance_score_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        calculate_seller_performance_score(sellers=None, seller_id='SEL001_edge')
