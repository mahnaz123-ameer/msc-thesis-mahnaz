from flask.sansio.scaffold import find_package
import json
import pytest


def test_find_package_01_normal_example():
    result = find_package(import_name='hello')
    assert type(result).__name__ == 'tuple'

def test_find_package_02_import_name():
    result = find_package(import_name='Alice')
    assert type(result).__name__ == 'tuple'

def test_find_package_03_empty_string_import_name():
    result = find_package(import_name='')
    assert type(result).__name__ == 'tuple'

def test_find_package_04_missing_value_import_name():
    result = find_package(import_name='__missing__')
    assert type(result).__name__ == 'tuple'

def test_find_package_05_none_input_import_name():
    with pytest.raises(AttributeError):
        find_package(import_name=None)

def test_find_package_06_alternate_value_import_name():
    result = find_package(import_name='hello_edge')
    assert type(result).__name__ == 'tuple'
