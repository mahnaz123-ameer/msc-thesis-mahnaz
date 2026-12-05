from black.ranges import sanitized_lines
import json
import pytest


def test_sanitized_lines_01_normal_example():
    result = sanitized_lines(lines=[(1, 4)], src_contents='1. import re\n2. def func(arg1,\n3.   arg2, arg3):\n4.   pass\n')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[[1, 4]]'

def test_sanitized_lines_02_example_lines():
    result = sanitized_lines(lines=[], src_contents='1. import re\n2. def func(arg1,\n3.   arg2, arg3):\n4.   pass\n')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_sanitized_lines_03_list_of_numbers_lines():
    with pytest.raises(TypeError):
        sanitized_lines(lines=[1, 2, 3], src_contents='1. import re\n2. def func(arg1,\n3.   arg2, arg3):\n4.   pass\n')

def test_sanitized_lines_04_list_of_texts_lines():
    with pytest.raises(ValueError):
        sanitized_lines(lines=['a', 'b'], src_contents='1. import re\n2. def func(arg1,\n3.   arg2, arg3):\n4.   pass\n')

def test_sanitized_lines_05_none_input_lines():
    with pytest.raises(TypeError):
        sanitized_lines(lines=None, src_contents='1. import re\n2. def func(arg1,\n3.   arg2, arg3):\n4.   pass\n')

def test_sanitized_lines_06_single_element_lines():
    with pytest.raises(TypeError):
        sanitized_lines(lines=[1], src_contents='1. import re\n2. def func(arg1,\n3.   arg2, arg3):\n4.   pass\n')

def test_sanitized_lines_07_duplicate_elements_lines():
    with pytest.raises(TypeError):
        sanitized_lines(lines=[1, 1], src_contents='1. import re\n2. def func(arg1,\n3.   arg2, arg3):\n4.   pass\n')

def test_sanitized_lines_08_from_the_library_s_tests_src_content():
    result = sanitized_lines(lines=[(1, 4)], src_contents='    1. import re\n    2. def func(arg1,\n    3.   arg2, arg3):\n    4.   pass')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[[1, 4]]'

def test_sanitized_lines_09_example_src_contents():
    result = sanitized_lines(lines=[(1, 4)], src_contents='x = 1\n')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[[1, 1]]'

def test_sanitized_lines_10_empty_string_src_contents():
    result = sanitized_lines(lines=[(1, 4)], src_contents='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'
