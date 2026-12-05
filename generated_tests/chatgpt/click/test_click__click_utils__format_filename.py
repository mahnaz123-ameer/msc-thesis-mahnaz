from click.utils import format_filename
import json
import pytest


def test_format_filename_01_normal_example():
    result = format_filename(filename='foo.txt')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"foo.txt"'

def test_format_filename_02_from_the_library_s_tests_filename():
    result = format_filename(filename='/x/foo.txt')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/x/foo.txt"'

def test_format_filename_03_from_the_library_s_tests_filename():
    result = format_filename(filename='/x/�.txt')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/x/�.txt"'

def test_format_filename_04_example_filename():
    result = format_filename(filename='example.txt')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"example.txt"'

def test_format_filename_05_empty_string_filename():
    result = format_filename(filename='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_format_filename_06_missing_value_filename():
    result = format_filename(filename='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__"'

def test_format_filename_07_none_input_filename():
    with pytest.raises(TypeError):
        format_filename(filename=None)

def test_format_filename_08_alternate_value_filename():
    result = format_filename(filename='foo.txt_edge')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"foo.txt_edge"'

def test_format_filename_09_from_the_library_s_tests_shorten():
    result = format_filename(filename='foo.txt', shorten=True)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"foo.txt"'

def test_format_filename_10_none_input_shorten():
    result = format_filename(filename='foo.txt', shorten=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"foo.txt"'
