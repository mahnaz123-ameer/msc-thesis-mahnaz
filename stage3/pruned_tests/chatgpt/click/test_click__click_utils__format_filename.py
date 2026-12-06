from click.utils import format_filename
import json
import pytest



def test_format_filename_02_from_the_library_s_tests_filename():
    result = format_filename(filename='/x/foo.txt')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"/x/foo.txt"'





def test_format_filename_07_none_input_filename():
    with pytest.raises(TypeError):
        format_filename(filename=None)


def test_format_filename_09_from_the_library_s_tests_shorten():
    result = format_filename(filename='foo.txt', shorten=True)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"foo.txt"'

def test_format_filename_10_none_input_shorten():
    result = format_filename(filename='foo.txt', shorten=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"foo.txt"'
