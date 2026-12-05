from fare import calculate_toll_adjustment
import json
import pytest


def test_calculate_toll_adjustment_01_normal_example():
    result = calculate_toll_adjustment(base_fare=120, toll_amount=1000)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1120'

def test_calculate_toll_adjustment_02_zero_base_fare():
    result = calculate_toll_adjustment(base_fare=0, toll_amount=1000)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1000'

def test_calculate_toll_adjustment_03_one_base_fare():
    result = calculate_toll_adjustment(base_fare=1, toll_amount=1000)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1001'

def test_calculate_toll_adjustment_04_base_fare():
    result = calculate_toll_adjustment(base_fare=10, toll_amount=1000)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1010'

def test_calculate_toll_adjustment_05_base_fare():
    result = calculate_toll_adjustment(base_fare=100, toll_amount=1000)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1100'

def test_calculate_toll_adjustment_06_negative_base_fare():
    result = calculate_toll_adjustment(base_fare=-1, toll_amount=1000)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_toll_adjustment_07_lower_boundary_base_fare():
    result = calculate_toll_adjustment(base_fare=119, toll_amount=1000)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1119'

def test_calculate_toll_adjustment_08_upper_boundary_base_fare():
    result = calculate_toll_adjustment(base_fare=121, toll_amount=1000)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1121'

def test_calculate_toll_adjustment_09_zero_toll_amount():
    result = calculate_toll_adjustment(base_fare=120, toll_amount=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '120'

def test_calculate_toll_adjustment_10_one_toll_amount():
    result = calculate_toll_adjustment(base_fare=120, toll_amount=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '121'
