from product import calculate_seller_revenue
import json
import pytest


def test_calculate_seller_revenue_01_normal_example():
    result = calculate_seller_revenue(products={'PRO001': {'seller_id': 'SEL001', 'price': 250, 'sold_count': 3}}, seller_id='SEL001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '750'

def test_calculate_seller_revenue_02_empty_products():
    result = calculate_seller_revenue(products={}, seller_id='SEL001')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_seller_revenue_03_none_input_products():
    with pytest.raises(AttributeError):
        calculate_seller_revenue(products=None, seller_id='SEL001')

def test_calculate_seller_revenue_04_unmatched_key_products():
    with pytest.raises(TypeError):
        calculate_seller_revenue(products={'__edge__': 1}, seller_id='SEL001')

def test_calculate_seller_revenue_05_empty_string_seller_id():
    result = calculate_seller_revenue(products={'PRO001': {'seller_id': 'SEL001', 'price': 250, 'sold_count': 3}}, seller_id='')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_seller_revenue_06_missing_value_seller_id():
    result = calculate_seller_revenue(products={'PRO001': {'seller_id': 'SEL001', 'price': 250, 'sold_count': 3}}, seller_id='__missing__')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_seller_revenue_07_none_input_seller_id():
    result = calculate_seller_revenue(products={'PRO001': {'seller_id': 'SEL001', 'price': 250, 'sold_count': 3}}, seller_id=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_seller_revenue_08_alternate_value_seller_id():
    result = calculate_seller_revenue(products={'PRO001': {'seller_id': 'SEL001', 'price': 250, 'sold_count': 3}}, seller_id='SEL001_edge')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_seller_revenue_09_combined_boundary_inputs():
    result = calculate_seller_revenue(products={}, seller_id='__missing__')
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_seller_revenue_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        calculate_seller_revenue(products=None, seller_id='SEL001_edge')
