from black.files import find_project_root
import json
import pytest


def test_find_project_root_01_normal_example():
    result = find_project_root(srcs=['C:\\work\\app\\a.py', 'D:\\tmp\\b.py'])
    assert type(result).__name__ == 'tuple'

def test_find_project_root_02_from_the_library_s_tests_srcs():
    result = find_project_root(srcs=['-'])
    assert type(result).__name__ == 'tuple'

def test_find_project_root_03_example_srcs():
    result = find_project_root(srcs=[])
    assert type(result).__name__ == 'tuple'

def test_find_project_root_04_list_of_numbers_srcs():
    with pytest.raises(TypeError):
        find_project_root(srcs=[1, 2, 3])

def test_find_project_root_05_list_of_texts_srcs():
    result = find_project_root(srcs=['a', 'b'])
    assert type(result).__name__ == 'tuple'

def test_find_project_root_06_none_input_srcs():
    result = find_project_root(srcs=None)
    assert type(result).__name__ == 'tuple'

def test_find_project_root_07_single_element_srcs():
    with pytest.raises(TypeError):
        find_project_root(srcs=[1])

def test_find_project_root_08_duplicate_elements_srcs():
    with pytest.raises(TypeError):
        find_project_root(srcs=[1, 1])

def test_find_project_root_09_sample_file_stdin_filename():
    result = find_project_root(srcs=['C:\\work\\app\\a.py', 'D:\\tmp\\b.py'], stdin_filename='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.txt')
    assert type(result).__name__ == 'tuple'

def test_find_project_root_10_sample_file_stdin_filename():
    result = find_project_root(srcs=['C:\\work\\app\\a.py', 'D:\\tmp\\b.py'], stdin_filename='/Users/mahnazameer/msc-thesis-mahnaz/backend/sample_files/example.py')
    assert type(result).__name__ == 'tuple'
