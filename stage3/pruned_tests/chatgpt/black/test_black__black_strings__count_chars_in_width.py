from black.strings import count_chars_in_width
import json
import pytest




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




def test_count_chars_in_width_09_negative_max_width():
    result = count_chars_in_width(line_str='hello', max_width=-1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

