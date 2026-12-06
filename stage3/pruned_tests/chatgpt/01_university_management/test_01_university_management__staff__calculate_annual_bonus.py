from staff import calculate_annual_bonus
import json
import pytest



def test_calculate_annual_bonus_02_zero_basic_salary():
    result = calculate_annual_bonus(basic_salary=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_annual_bonus_03_one_basic_salary():
    result = calculate_annual_bonus(basic_salary=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'



def test_calculate_annual_bonus_06_negative_basic_salary():
    result = calculate_annual_bonus(basic_salary=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_annual_bonus_09_bonus_months():
    result = calculate_annual_bonus(basic_salary=50000, bonus_months=12)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '600000'

def test_calculate_annual_bonus_10_zero_bonus_months():
    result = calculate_annual_bonus(basic_salary=50000, bonus_months=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
