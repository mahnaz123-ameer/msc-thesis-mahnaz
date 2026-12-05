from lab import calculate_lab_bill
import json
import pytest


def test_calculate_lab_bill_01_normal_example():
    result = calculate_lab_bill(tests=['sample'], test_prices={'TP001': 250})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_lab_bill_02_empty_tests():
    result = calculate_lab_bill(tests=[], test_prices={'TP001': 250})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_lab_bill_03_none_input_tests():
    result = calculate_lab_bill(tests=None, test_prices={'TP001': 250})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_lab_bill_04_single_element_tests():
    result = calculate_lab_bill(tests=[1], test_prices={'TP001': 250})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_lab_bill_05_duplicate_elements_tests():
    result = calculate_lab_bill(tests=[1, 1], test_prices={'TP001': 250})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_lab_bill_06_empty_test_prices():
    result = calculate_lab_bill(tests=['sample'], test_prices={})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_lab_bill_07_none_input_test_prices():
    with pytest.raises(TypeError):
        calculate_lab_bill(tests=['sample'], test_prices=None)

def test_calculate_lab_bill_08_unmatched_key_test_prices():
    result = calculate_lab_bill(tests=['sample'], test_prices={'__edge__': 1})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_lab_bill_09_combined_boundary_inputs():
    result = calculate_lab_bill(tests=[], test_prices=None)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_lab_bill_10_combined_boundary_inputs():
    result = calculate_lab_bill(tests=None, test_prices={})
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'
