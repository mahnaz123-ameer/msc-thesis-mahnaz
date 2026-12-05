from httpx._urlparse import normalize_path
import pytest


def test_normalize_path_01_baseline_example():
    result = normalize_path(path='/items/1')
    assert type(result).__name__ == 'str'

def test_normalize_path_02_home_page_path():
    result = normalize_path(path='/')
    assert type(result).__name__ == 'str'

def test_normalize_path_03_example_path():
    result = normalize_path(path='/tmp/example.txt')
    assert type(result).__name__ == 'str'

def test_normalize_path_04_string_edge_path():
    result = normalize_path(path='')
    assert type(result).__name__ == 'str'

def test_normalize_path_05_string_edge_path():
    with pytest.raises(TypeError):
        normalize_path(path=None)

def test_normalize_path_06_string_edge_path():
    result = normalize_path(path='x')
    assert type(result).__name__ == 'str'

def test_normalize_path_07_string_edge_path():
    result = normalize_path(path='test')
    assert type(result).__name__ == 'str'

def test_normalize_path_08_string_edge_path():
    result = normalize_path(path='__missing__')
    assert type(result).__name__ == 'str'

def test_normalize_path_09_string_edge_path():
    result = normalize_path(path='0')
    assert type(result).__name__ == 'str'

def test_normalize_path_10_string_edge_path():
    result = normalize_path(path='https://example.com')
    assert type(result).__name__ == 'str'

def test_normalize_path_11_string_edge_path():
    result = normalize_path(path='aaaaaaaaaaaaaaaaaaaa')
    assert type(result).__name__ == 'str'

def test_normalize_path_12_string_edge_path():
    result = normalize_path(path='invalid')
    assert type(result).__name__ == 'str'
