from black.files import find_pyproject_toml
import json
import pytest


def test_find_pyproject_toml_01_normal_example():
    result = find_pyproject_toml(path_search_start=['C:\\work\\app\\a.py', 'D:\\tmp\\b.py'])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_find_pyproject_toml_02_example_path_search_start():
    result = find_pyproject_toml(path_search_start=['hello'])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_find_pyproject_toml_03_empty_list_path_search_start():
    result = find_pyproject_toml(path_search_start=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_find_pyproject_toml_04_list_of_numbers_path_search_start():
    with pytest.raises(TypeError):
        find_pyproject_toml(path_search_start=[1, 2, 3])

def test_find_pyproject_toml_05_list_of_texts_path_search_start():
    result = find_pyproject_toml(path_search_start=['a', 'b'])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_find_pyproject_toml_06_none_input_path_search_start():
    result = find_pyproject_toml(path_search_start=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_find_pyproject_toml_07_single_element_path_search_start():
    with pytest.raises(TypeError):
        find_pyproject_toml(path_search_start=[1])

def test_find_pyproject_toml_08_duplicate_elements_path_search_start():
    with pytest.raises(TypeError):
        find_pyproject_toml(path_search_start=[1, 1])

def test_find_pyproject_toml_09_sample_file_stdin_filename():
    result = find_pyproject_toml(path_search_start=['C:\\work\\app\\a.py', 'D:\\tmp\\b.py'], stdin_filename='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.txt')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_find_pyproject_toml_10_sample_file_stdin_filename():
    result = find_pyproject_toml(path_search_start=['C:\\work\\app\\a.py', 'D:\\tmp\\b.py'], stdin_filename='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.py')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
