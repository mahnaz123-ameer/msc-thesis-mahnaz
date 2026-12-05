from billing import calculate_bed_charge
import json
import pytest


def test_calculate_bed_charge_01_normal_example():
    result = calculate_bed_charge(ward_type='standard', days=30)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bed_charge_02_empty_string_ward_type():
    result = calculate_bed_charge(ward_type='', days=30)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bed_charge_03_missing_value_ward_type():
    result = calculate_bed_charge(ward_type='__missing__', days=30)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bed_charge_04_none_input_ward_type():
    result = calculate_bed_charge(ward_type=None, days=30)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bed_charge_05_alternate_value_ward_type():
    result = calculate_bed_charge(ward_type='standard_edge', days=30)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bed_charge_06_zero_days():
    result = calculate_bed_charge(ward_type='standard', days=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bed_charge_07_one_days():
    result = calculate_bed_charge(ward_type='standard', days=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bed_charge_08_days():
    result = calculate_bed_charge(ward_type='standard', days=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bed_charge_09_days():
    result = calculate_bed_charge(ward_type='standard', days=100)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_bed_charge_10_negative_days():
    result = calculate_bed_charge(ward_type='standard', days=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
