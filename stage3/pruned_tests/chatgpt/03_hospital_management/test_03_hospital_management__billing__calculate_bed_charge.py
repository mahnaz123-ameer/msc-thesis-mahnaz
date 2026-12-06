from billing import calculate_bed_charge
import json
import pytest


def test_calculate_bed_charge_01_normal_example():
    result = calculate_bed_charge(ward_type='standard', days=30)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_bed_charge_04_none_input_ward_type():
    result = calculate_bed_charge(ward_type=None, days=30)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'






def test_calculate_bed_charge_10_negative_days():
    result = calculate_bed_charge(ward_type='standard', days=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
