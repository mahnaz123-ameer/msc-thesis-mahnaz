from requests.utils import select_proxy
import json
import pytest


def test_select_proxy_01_normal_example():
    result = select_proxy(url='https://example.com', proxies={'key': 'hello'})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_select_proxy_02_empty_string_url():
    result = select_proxy(url='', proxies={'key': 'hello'})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_select_proxy_03_missing_value_url():
    result = select_proxy(url='__missing__', proxies={'key': 'hello'})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_select_proxy_04_none_input_url():
    result = select_proxy(url=None, proxies={'key': 'hello'})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_select_proxy_05_alternate_value_url():
    result = select_proxy(url='https://example.com_edge', proxies={'key': 'hello'})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_select_proxy_06_nothing_none_proxies():
    result = select_proxy(url='https://example.com', proxies=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_select_proxy_07_empty_dictionary_proxies():
    result = select_proxy(url='https://example.com', proxies={})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_select_proxy_08_proxies():
    result = select_proxy(url='https://example.com', proxies={'key': 'value'})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_select_proxy_09_unmatched_key_proxies():
    result = select_proxy(url='https://example.com', proxies={'__edge__': 1})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_select_proxy_10_combined_boundary_inputs():
    result = select_proxy(url='', proxies={})
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
