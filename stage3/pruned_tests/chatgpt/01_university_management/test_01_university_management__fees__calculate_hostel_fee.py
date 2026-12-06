from fees import calculate_hostel_fee
import json
import pytest


def test_calculate_hostel_fee_01_normal_example():
    result = calculate_hostel_fee(months=12)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '96000'

def test_calculate_hostel_fee_02_zero_months():
    result = calculate_hostel_fee(months=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'




def test_calculate_hostel_fee_06_negative_months():
    result = calculate_hostel_fee(months=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_hostel_fee_09_room_type():
    result = calculate_hostel_fee(months=12, room_type='standard')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

