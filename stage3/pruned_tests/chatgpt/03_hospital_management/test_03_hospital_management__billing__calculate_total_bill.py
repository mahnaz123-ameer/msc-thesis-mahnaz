from billing import calculate_total_bill
import json
import pytest


def test_calculate_total_bill_01_normal_example():
    result = calculate_total_bill(consultation=10, bed_charge=10, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '40'




def test_calculate_total_bill_05_negative_consultation():
    result = calculate_total_bill(consultation=-1, bed_charge=10, medicine=10, lab_tests=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'





