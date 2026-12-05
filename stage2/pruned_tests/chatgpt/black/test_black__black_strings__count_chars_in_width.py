from black.strings import count_chars_in_width
import json
import pytest


def test_count_chars_in_width_01_normal_example():
    result = count_chars_in_width(line_str='hello', max_width=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5'

def test_count_chars_in_width_02_empty_string_line_str():
    result = count_chars_in_width(line_str='', max_width=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_chars_in_width_03_missing_value_line_str():
    result = count_chars_in_width(line_str='__missing__', max_width=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_count_chars_in_width_04_none_input_line_str():
    with pytest.raises(TypeError):
        count_chars_in_width(line_str=None, max_width=10)

def test_count_chars_in_width_05_alternate_value_line_str():
    result = count_chars_in_width(line_str='hello_edge', max_width=10)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_count_chars_in_width_06_zero_max_width():
    result = count_chars_in_width(line_str='hello', max_width=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_chars_in_width_07_one_max_width():
    result = count_chars_in_width(line_str='hello', max_width=1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_count_chars_in_width_08_max_width():
    result = count_chars_in_width(line_str='hello', max_width=100)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5'

def test_count_chars_in_width_09_negative_max_width():
    result = count_chars_in_width(line_str='hello', max_width=-1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_count_chars_in_width_10_lower_boundary_max_width():
    result = count_chars_in_width(line_str='hello', max_width=9)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5'
