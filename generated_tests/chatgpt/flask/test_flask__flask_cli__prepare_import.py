from flask.cli import prepare_import
import json
import pytest


def test_prepare_import_01_normal_example():
    result = prepare_import(path='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.py')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"example"'

def test_prepare_import_02_sample_file_path():
    result = prepare_import(path='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.txt')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"example.txt"'

def test_prepare_import_03_sample_file_path():
    result = prepare_import(path='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.json')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"example.json"'

def test_prepare_import_04_sample_file_path():
    result = prepare_import(path='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.ini')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"example.ini"'

def test_prepare_import_05_sample_file_path():
    result = prepare_import(path='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/pyproject.toml')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"pyproject.toml"'

def test_prepare_import_06_sample_file_path():
    result = prepare_import(path='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.html')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"example.html"'

def test_prepare_import_07_sample_file_path():
    result = prepare_import(path='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.md')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"example.md"'

def test_prepare_import_08_sample_file_path():
    result = prepare_import(path='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.csv')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"example.csv"'

def test_prepare_import_09_empty_string_path():
    result = prepare_import(path='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"T"'

def test_prepare_import_10_missing_value_path():
    result = prepare_import(path='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__"'
