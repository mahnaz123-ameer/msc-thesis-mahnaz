from staff import calculate_net_salary
import json
import pytest


def test_calculate_net_salary_01_normal_example():
    result = calculate_net_salary(gross_salary=50000, tax=5, provident_fund=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '49985'





def test_calculate_net_salary_06_negative_gross_salary():
    result = calculate_net_salary(gross_salary=-1, tax=5, provident_fund=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'




