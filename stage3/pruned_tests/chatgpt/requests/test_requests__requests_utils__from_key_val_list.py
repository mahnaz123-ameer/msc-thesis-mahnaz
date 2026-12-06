from requests.utils import from_key_val_list
import json
import pytest


def test_from_key_val_list_01_normal_example():
    result = from_key_val_list(value={})
    assert type(result).__name__ == 'OrderedDict'

def test_from_key_val_list_02_nothing_none_value():
    result = from_key_val_list(value=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_from_key_val_list_03_value():
    result = from_key_val_list(value={'key': 'value'})
    assert type(result).__name__ == 'OrderedDict'

def test_from_key_val_list_04_unmatched_key_value():
    result = from_key_val_list(value={'__edge__': 1})
    assert type(result).__name__ == 'OrderedDict'






