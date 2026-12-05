from flask.helpers import get_root_path
import pytest


def test_get_root_path_01_baseline_example():
    result = get_root_path(import_name='hello')
    assert type(result).__name__ == 'str'

def test_get_root_path_02_import_name():
    result = get_root_path(import_name='Alice')
    assert type(result).__name__ == 'str'

def test_get_root_path_03_string_edge_import_name():
    result = get_root_path(import_name='')
    assert type(result).__name__ == 'str'

def test_get_root_path_04_string_edge_import_name():
    with pytest.raises(AttributeError):
        get_root_path(import_name=None)

def test_get_root_path_05_string_edge_import_name():
    result = get_root_path(import_name='x')
    assert type(result).__name__ == 'str'

def test_get_root_path_06_string_edge_import_name():
    result = get_root_path(import_name='test')
    assert type(result).__name__ == 'str'

def test_get_root_path_07_string_edge_import_name():
    result = get_root_path(import_name='__missing__')
    assert type(result).__name__ == 'str'

def test_get_root_path_08_string_edge_import_name():
    result = get_root_path(import_name='/')
    assert type(result).__name__ == 'str'

def test_get_root_path_09_string_edge_import_name():
    result = get_root_path(import_name='0')
    assert type(result).__name__ == 'str'

def test_get_root_path_10_string_edge_import_name():
    result = get_root_path(import_name='https://example.com')
    assert type(result).__name__ == 'str'

def test_get_root_path_11_string_edge_import_name():
    result = get_root_path(import_name='aaaaaaaaaaaaaaaaaaaa')
    assert type(result).__name__ == 'str'

def test_get_root_path_12_string_edge_import_name():
    result = get_root_path(import_name='invalid')
    assert type(result).__name__ == 'str'
