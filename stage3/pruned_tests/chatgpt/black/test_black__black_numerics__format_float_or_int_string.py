from black.numerics import format_float_or_int_string
import json
import pytest


def test_format_float_or_int_string_01_normal_example():
    result = format_float_or_int_string(text='hello world')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello world"'



def test_format_float_or_int_string_04_none_input_text():
    with pytest.raises(TypeError):
        format_float_or_int_string(text=None)


def test_format_float_or_int_string_additional_06_edge_string_text():
    result = format_float_or_int_string(text='edge')
    assert type(result).__name__ == 'str'




