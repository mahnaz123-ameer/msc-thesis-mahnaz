from billing import apply_insurance
import json
import pytest


def test_apply_insurance_01_normal_example():
    result = apply_insurance(total_bill=10, insurance_coverage_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '9.0'

def test_apply_insurance_02_zero_total_bill():
    result = apply_insurance(total_bill=0, insurance_coverage_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'



def test_apply_insurance_05_negative_total_bill():
    result = apply_insurance(total_bill=-1, insurance_coverage_percent=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_apply_insurance_08_zero_insurance_coverage_percent():
    result = apply_insurance(total_bill=10, insurance_coverage_percent=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'


def test_apply_insurance_10_insurance_coverage_percent():
    result = apply_insurance(total_bill=10, insurance_coverage_percent=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'
