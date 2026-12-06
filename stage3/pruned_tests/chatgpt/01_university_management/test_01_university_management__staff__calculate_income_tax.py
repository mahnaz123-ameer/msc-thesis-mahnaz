from staff import calculate_income_tax
import json
import pytest



def test_calculate_income_tax_02_zero_gross_salary():
    result = calculate_income_tax(gross_salary=0)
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


def test_calculate_income_tax_additional_09_boundary_value_gross_salary():
    result = calculate_income_tax(gross_salary=2)
    assert type(result).__name__ == 'int'

