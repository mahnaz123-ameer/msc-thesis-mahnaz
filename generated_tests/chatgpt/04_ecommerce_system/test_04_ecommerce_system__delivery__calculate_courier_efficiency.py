from delivery import calculate_courier_efficiency
import json
import pytest


def test_calculate_courier_efficiency_01_normal_example():
    result = calculate_courier_efficiency(couriers=[], deliveries={'DEL001': {'courier_id': 'COU001', 'status': 'active'}}, courier_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_courier_efficiency_02_list_of_numbers_couriers():
    result = calculate_courier_efficiency(couriers=[1, 2, 3], deliveries={'DEL001': {'courier_id': 'COU001', 'status': 'active'}}, courier_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_courier_efficiency_03_list_of_texts_couriers():
    result = calculate_courier_efficiency(couriers=['a', 'b'], deliveries={'DEL001': {'courier_id': 'COU001', 'status': 'active'}}, courier_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_courier_efficiency_04_none_input_couriers():
    result = calculate_courier_efficiency(couriers=None, deliveries={'DEL001': {'courier_id': 'COU001', 'status': 'active'}}, courier_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_courier_efficiency_05_single_element_couriers():
    result = calculate_courier_efficiency(couriers=[1], deliveries={'DEL001': {'courier_id': 'COU001', 'status': 'active'}}, courier_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_courier_efficiency_06_duplicate_elements_couriers():
    result = calculate_courier_efficiency(couriers=[1, 1], deliveries={'DEL001': {'courier_id': 'COU001', 'status': 'active'}}, courier_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_courier_efficiency_07_empty_deliveries():
    result = calculate_courier_efficiency(couriers=[], deliveries={}, courier_id='COU001')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_courier_efficiency_08_none_input_deliveries():
    with pytest.raises(AttributeError):
        calculate_courier_efficiency(couriers=[], deliveries=None, courier_id='COU001')

def test_calculate_courier_efficiency_09_unmatched_key_deliveries():
    with pytest.raises(AttributeError):
        calculate_courier_efficiency(couriers=[], deliveries={'__edge__': 1}, courier_id='COU001')

def test_calculate_courier_efficiency_10_empty_string_courier_id():
    result = calculate_courier_efficiency(couriers=[], deliveries={'DEL001': {'courier_id': 'COU001', 'status': 'active'}}, courier_id='')
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'
