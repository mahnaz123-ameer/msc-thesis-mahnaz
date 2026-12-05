from black.files import parse_pyproject_toml
import json
import pytest


def test_parse_pyproject_toml_01_normal_example():
    result = parse_pyproject_toml(path_config='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/pyproject.toml')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"line_length": 88}'

def test_parse_pyproject_toml_02_sample_file_path_config():
    with pytest.raises(Exception):
        parse_pyproject_toml(path_config='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.txt')

def test_parse_pyproject_toml_03_sample_file_path_config():
    with pytest.raises(Exception):
        parse_pyproject_toml(path_config='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.py')

def test_parse_pyproject_toml_04_sample_file_path_config():
    with pytest.raises(Exception):
        parse_pyproject_toml(path_config='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.json')

def test_parse_pyproject_toml_05_sample_file_path_config():
    with pytest.raises(Exception):
        parse_pyproject_toml(path_config='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.ini')

def test_parse_pyproject_toml_06_sample_file_path_config():
    with pytest.raises(Exception):
        parse_pyproject_toml(path_config='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.html')

def test_parse_pyproject_toml_07_sample_file_path_config():
    with pytest.raises(Exception):
        parse_pyproject_toml(path_config='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.md')

def test_parse_pyproject_toml_08_sample_file_path_config():
    with pytest.raises(Exception):
        parse_pyproject_toml(path_config='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.csv')

def test_parse_pyproject_toml_09_empty_string_path_config():
    with pytest.raises(Exception):
        parse_pyproject_toml(path_config='')

def test_parse_pyproject_toml_10_missing_value_path_config():
    with pytest.raises(Exception):
        parse_pyproject_toml(path_config='__missing__')
