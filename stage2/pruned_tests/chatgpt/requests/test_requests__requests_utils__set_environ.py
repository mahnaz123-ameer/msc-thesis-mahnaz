from requests.utils import set_environ
import json
import pytest


def test_set_environ_01_normal_example():
    result = set_environ(env_name='no_proxy', value='192.168.0.0/24,127.0.0.1,localhost.localdomain')
    assert type(result).__name__ == '_GeneratorContextManager'

def test_set_environ_02_example_env_name():
    result = set_environ(env_name='hello', value='192.168.0.0/24,127.0.0.1,localhost.localdomain')
    assert type(result).__name__ == '_GeneratorContextManager'

def test_set_environ_03_env_name():
    result = set_environ(env_name='Alice', value='192.168.0.0/24,127.0.0.1,localhost.localdomain')
    assert type(result).__name__ == '_GeneratorContextManager'

def test_set_environ_04_empty_string_env_name():
    result = set_environ(env_name='', value='192.168.0.0/24,127.0.0.1,localhost.localdomain')
    assert type(result).__name__ == '_GeneratorContextManager'

def test_set_environ_05_missing_value_env_name():
    result = set_environ(env_name='__missing__', value='192.168.0.0/24,127.0.0.1,localhost.localdomain')
    assert type(result).__name__ == '_GeneratorContextManager'

def test_set_environ_06_none_input_env_name():
    result = set_environ(env_name=None, value='192.168.0.0/24,127.0.0.1,localhost.localdomain')
    assert type(result).__name__ == '_GeneratorContextManager'

def test_set_environ_07_alternate_value_env_name():
    result = set_environ(env_name='no_proxy_edge', value='192.168.0.0/24,127.0.0.1,localhost.localdomain')
    assert type(result).__name__ == '_GeneratorContextManager'

def test_set_environ_08_example_value():
    result = set_environ(env_name='no_proxy', value='hello')
    assert type(result).__name__ == '_GeneratorContextManager'

def test_set_environ_09_nothing_none_value():
    result = set_environ(env_name='no_proxy', value=None)
    assert type(result).__name__ == '_GeneratorContextManager'

def test_set_environ_10_empty_string_value():
    result = set_environ(env_name='no_proxy', value='')
    assert type(result).__name__ == '_GeneratorContextManager'
