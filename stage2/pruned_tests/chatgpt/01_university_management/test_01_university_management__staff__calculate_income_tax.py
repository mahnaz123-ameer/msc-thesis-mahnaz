from staff import calculate_income_tax
import json
import pytest


def test_calculate_income_tax_01_normal_example():
    result = calculate_income_tax(gross_salary=50000)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2083.33'

def test_calculate_income_tax_02_zero_gross_salary():
    result = calculate_income_tax(gross_salary=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_income_tax_03_one_gross_salary():
    result = calculate_income_tax(gross_salary=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_income_tax_04_gross_salary():
    result = calculate_income_tax(gross_salary=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_income_tax_05_gross_salary():
    result = calculate_income_tax(gross_salary=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_income_tax_06_negative_gross_salary():
    result = calculate_income_tax(gross_salary=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_income_tax_07_lower_boundary_gross_salary():
    result = calculate_income_tax(gross_salary=49999)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2083.23'

def test_calculate_income_tax_08_upper_boundary_gross_salary():
    result = calculate_income_tax(gross_salary=50001)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2083.43'

def test_calculate_income_tax_additional_09_boundary_value_gross_salary():
    result = calculate_income_tax(gross_salary=2)
    assert type(result).__name__ == 'int'

def test_calculate_income_tax_additional_10_boundary_value_gross_salary():
    result = calculate_income_tax(gross_salary=3)
    assert type(result).__name__ == 'int'
