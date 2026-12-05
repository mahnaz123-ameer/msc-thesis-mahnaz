from requests.utils import is_valid_cidr
import json
import pytest


def test_is_valid_cidr_01_normal_example():
    result = is_valid_cidr(string_network='192.168.1.0/24')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_valid_cidr_02_example_string_network():
    result = is_valid_cidr(string_network='hello')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_valid_cidr_03_empty_string_string_network():
    result = is_valid_cidr(string_network='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_valid_cidr_04_missing_value_string_network():
    result = is_valid_cidr(string_network='__missing__')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_valid_cidr_05_none_input_string_network():
    with pytest.raises(AttributeError):
        is_valid_cidr(string_network=None)

def test_is_valid_cidr_06_alternate_value_string_network():
    result = is_valid_cidr(string_network='192.168.1.0/24_edge')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_valid_cidr_additional_07_edge_string_string_network():
    result = is_valid_cidr(string_network='edge')
    assert type(result).__name__ == 'bool'

def test_is_valid_cidr_additional_08_edge_string_string_network():
    result = is_valid_cidr(string_network='test')
    assert type(result).__name__ == 'bool'

def test_is_valid_cidr_additional_09_edge_string_string_network():
    result = is_valid_cidr(string_network='unknown')
    assert type(result).__name__ == 'bool'

def test_is_valid_cidr_additional_10_edge_string_string_network():
    result = is_valid_cidr(string_network='x')
    assert type(result).__name__ == 'bool'
