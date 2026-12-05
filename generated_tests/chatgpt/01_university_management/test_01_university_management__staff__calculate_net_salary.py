from staff import calculate_net_salary
import json
import pytest


def test_calculate_net_salary_01_normal_example():
    result = calculate_net_salary(gross_salary=50000, tax=5, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '49985'

def test_calculate_net_salary_02_zero_gross_salary():
    result = calculate_net_salary(gross_salary=0, tax=5, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '-15'

def test_calculate_net_salary_03_one_gross_salary():
    result = calculate_net_salary(gross_salary=1, tax=5, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '-14'

def test_calculate_net_salary_04_gross_salary():
    result = calculate_net_salary(gross_salary=10, tax=5, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '-5'

def test_calculate_net_salary_05_gross_salary():
    result = calculate_net_salary(gross_salary=100, tax=5, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '85'

def test_calculate_net_salary_06_negative_gross_salary():
    result = calculate_net_salary(gross_salary=-1, tax=5, provident_fund=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_net_salary_07_lower_boundary_gross_salary():
    result = calculate_net_salary(gross_salary=49999, tax=5, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '49984'

def test_calculate_net_salary_08_upper_boundary_gross_salary():
    result = calculate_net_salary(gross_salary=50001, tax=5, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '49986'

def test_calculate_net_salary_09_zero_tax():
    result = calculate_net_salary(gross_salary=50000, tax=0, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '49990'

def test_calculate_net_salary_10_one_tax():
    result = calculate_net_salary(gross_salary=50000, tax=1, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '49989'
