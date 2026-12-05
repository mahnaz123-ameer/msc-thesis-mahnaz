from account import get_all_active_accounts
import json
import pytest


def test_get_all_active_accounts_01_normal_example():
    result = get_all_active_accounts(accounts={'ACC001': {'active': True}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"ACC001": {"active": true}}'

def test_get_all_active_accounts_02_empty_accounts():
    result = get_all_active_accounts(accounts={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_all_active_accounts_03_none_input_accounts():
    with pytest.raises(AttributeError):
        get_all_active_accounts(accounts=None)

def test_get_all_active_accounts_04_unmatched_key_accounts():
    with pytest.raises(TypeError):
        get_all_active_accounts(accounts={'__edge__': 1})

def test_get_all_active_accounts_additional_05_alternate_mapping_accounts():
    with pytest.raises(TypeError):
        get_all_active_accounts(accounts={'__case_0__': 0})

def test_get_all_active_accounts_additional_06_alternate_mapping_accounts():
    with pytest.raises(TypeError):
        get_all_active_accounts(accounts={'__case_1__': 1})

def test_get_all_active_accounts_additional_07_alternate_mapping_accounts():
    with pytest.raises(TypeError):
        get_all_active_accounts(accounts={'__case_2__': 2})

def test_get_all_active_accounts_additional_08_alternate_mapping_accounts():
    with pytest.raises(TypeError):
        get_all_active_accounts(accounts={'__case_3__': 3})

def test_get_all_active_accounts_additional_09_alternate_mapping_accounts():
    with pytest.raises(TypeError):
        get_all_active_accounts(accounts={'__case_4__': 4})

def test_get_all_active_accounts_additional_10_alternate_mapping_accounts():
    with pytest.raises(TypeError):
        get_all_active_accounts(accounts={'__case_5__': 5})
