from promotions import calculate_bundle_discount
import json
import pytest



def test_calculate_bundle_discount_02_empty_item_prices():
    result = calculate_bundle_discount(item_prices=[], bundle_discount_percent=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bundle_discount_03_none_input_item_prices():
    result = calculate_bundle_discount(item_prices=None, bundle_discount_percent=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bundle_discount_04_single_element_item_prices():
    result = calculate_bundle_discount(item_prices=[1], bundle_discount_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.9'

def test_calculate_bundle_discount_05_duplicate_elements_item_prices():
    result = calculate_bundle_discount(item_prices=[1, 1], bundle_discount_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.8'

def test_calculate_bundle_discount_06_zero_bundle_discount_percent():
    result = calculate_bundle_discount(item_prices=[250, 500, 250], bundle_discount_percent=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bundle_discount_07_one_bundle_discount_percent():
    result = calculate_bundle_discount(item_prices=[250, 500, 250], bundle_discount_percent=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '990.0'


def test_calculate_bundle_discount_09_negative_bundle_discount_percent():
    result = calculate_bundle_discount(item_prices=[250, 500, 250], bundle_discount_percent=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

