from staff import is_leave_eligible
import json
import pytest





def test_is_leave_eligible_04_leave_balance():
    result = is_leave_eligible(leave_balance=10, days_requested=10)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'


def test_is_leave_eligible_06_negative_leave_balance():
    result = is_leave_eligible(leave_balance=-1, days_requested=10)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'



def test_is_leave_eligible_09_zero_days_requested():
    result = is_leave_eligible(leave_balance=5000, days_requested=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_leave_eligible_10_one_days_requested():
    result = is_leave_eligible(leave_balance=5000, days_requested=1)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'
