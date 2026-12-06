from fees import calculate_meal_charges
import json
import pytest


def test_calculate_meal_charges_01_normal_example():
    result = calculate_meal_charges(days=30)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '4500'

def test_calculate_meal_charges_02_zero_days():
    result = calculate_meal_charges(days=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'




def test_calculate_meal_charges_06_negative_days():
    result = calculate_meal_charges(days=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_meal_charges_09_empty_string_plan():
    result = calculate_meal_charges(days=30, plan='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

