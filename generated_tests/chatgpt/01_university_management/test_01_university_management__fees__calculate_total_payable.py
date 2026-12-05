from fees import calculate_total_payable
import json
import pytest


def test_calculate_total_payable_01_normal_example():
    result = calculate_total_payable(tuition=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_calculate_total_payable_02_zero_tuition():
    result = calculate_total_payable(tuition=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_total_payable_03_one_tuition():
    result = calculate_total_payable(tuition=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_calculate_total_payable_04_tuition():
    result = calculate_total_payable(tuition=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100'

def test_calculate_total_payable_05_negative_tuition():
    result = calculate_total_payable(tuition=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_total_payable_06_lower_boundary_tuition():
    result = calculate_total_payable(tuition=9)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '9'

def test_calculate_total_payable_07_upper_boundary_tuition():
    result = calculate_total_payable(tuition=11)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '11'

def test_calculate_total_payable_08_one_fine():
    result = calculate_total_payable(tuition=10, fine=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '11'

def test_calculate_total_payable_09_fine():
    result = calculate_total_payable(tuition=10, fine=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '20'

def test_calculate_total_payable_10_fine():
    result = calculate_total_payable(tuition=10, fine=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '110'
