from fees import calculate_total_payable
import json
import pytest


def test_calculate_total_payable_01_normal_example():
    result = calculate_total_payable(tuition=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'




def test_calculate_total_payable_05_negative_tuition():
    result = calculate_total_payable(tuition=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_total_payable_08_one_fine():
    result = calculate_total_payable(tuition=10, fine=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '11'


