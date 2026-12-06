from flask.cli import prepare_import
import json
from pathlib import Path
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






def test_prepare_import_09_empty_string_path():
    result = prepare_import(path='')
    assert type(result).__name__ == 'str'
    assert result == Path.cwd().name

