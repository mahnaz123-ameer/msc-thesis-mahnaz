from billing import calculate_total_bill
import json
import pytest


def test_calculate_total_bill_01_normal_example():
    result = calculate_total_bill(consultation=10, bed_charge=10, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '40'

def test_calculate_total_bill_02_zero_consultation():
    result = calculate_total_bill(consultation=0, bed_charge=10, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '30'

def test_calculate_total_bill_03_one_consultation():
    result = calculate_total_bill(consultation=1, bed_charge=10, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '31'

def test_calculate_total_bill_04_consultation():
    result = calculate_total_bill(consultation=100, bed_charge=10, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '130'

def test_calculate_total_bill_05_negative_consultation():
    result = calculate_total_bill(consultation=-1, bed_charge=10, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_total_bill_06_lower_boundary_consultation():
    result = calculate_total_bill(consultation=9, bed_charge=10, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '39'

def test_calculate_total_bill_07_upper_boundary_consultation():
    result = calculate_total_bill(consultation=11, bed_charge=10, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '41'

def test_calculate_total_bill_08_zero_bed_charge():
    result = calculate_total_bill(consultation=10, bed_charge=0, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '30'

def test_calculate_total_bill_09_one_bed_charge():
    result = calculate_total_bill(consultation=10, bed_charge=1, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '31'

def test_calculate_total_bill_10_bed_charge():
    result = calculate_total_bill(consultation=10, bed_charge=100, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '130'
