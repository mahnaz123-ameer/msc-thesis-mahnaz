from loans import calculate_total_repayment
import json
import pytest


def test_calculate_total_repayment_01_normal_example():
    result = calculate_total_repayment(emi=10, tenure_months=12)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '120'

def test_calculate_total_repayment_02_zero_emi():
    result = calculate_total_repayment(emi=0, tenure_months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_total_repayment_03_one_emi():
    result = calculate_total_repayment(emi=1, tenure_months=12)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12'

def test_calculate_total_repayment_04_emi():
    result = calculate_total_repayment(emi=100, tenure_months=12)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1200'

def test_calculate_total_repayment_05_negative_emi():
    result = calculate_total_repayment(emi=-1, tenure_months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_total_repayment_06_lower_boundary_emi():
    result = calculate_total_repayment(emi=9, tenure_months=12)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '108'

def test_calculate_total_repayment_07_upper_boundary_emi():
    result = calculate_total_repayment(emi=11, tenure_months=12)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '132'

def test_calculate_total_repayment_08_zero_tenure_months():
    result = calculate_total_repayment(emi=10, tenure_months=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_total_repayment_09_one_tenure_months():
    result = calculate_total_repayment(emi=10, tenure_months=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_calculate_total_repayment_10_tenure_months():
    result = calculate_total_repayment(emi=10, tenure_months=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '100'
