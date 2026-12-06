from transactions import check_daily_limit
import json
import pytest


def test_check_daily_limit_01_normal_example():
    result = check_daily_limit(history={'ACC001': [{'amount': 1000, 'type': 'withdrawal'}]}, account_id='ACC001', new_amount=1000)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_check_daily_limit_02_empty_history():
    result = check_daily_limit(history={}, account_id='ACC001', new_amount=1000)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_check_daily_limit_03_none_input_history():
    with pytest.raises(AttributeError):
        check_daily_limit(history=None, account_id='ACC001', new_amount=1000)

def test_check_daily_limit_04_unmatched_key_history():
    result = check_daily_limit(history={'__edge__': 1}, account_id='ACC001', new_amount=1000)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'



def test_check_daily_limit_07_none_input_account_id():
    result = check_daily_limit(history={'ACC001': [{'amount': 1000, 'type': 'withdrawal'}]}, account_id=None, new_amount=1000)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'



