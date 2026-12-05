from requests.utils import parse_dict_header
import json
import pytest


def test_parse_dict_header_01_normal_example():
    result = parse_dict_header(value='foo="is a fish", bar="as well"')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"foo": "is a fish", "bar": "as well"}'

def test_parse_dict_header_02_example_value():
    result = parse_dict_header(value='hello')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"hello": null}'

def test_parse_dict_header_03_empty_string_value():
    result = parse_dict_header(value='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_parse_dict_header_04_missing_value_value():
    result = parse_dict_header(value='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"__missing__": null}'

def test_parse_dict_header_05_none_input_value():
    with pytest.raises(TypeError):
        parse_dict_header(value=None)

def test_parse_dict_header_06_alternate_value_value():
    result = parse_dict_header(value='foo="is a fish", bar="as well"_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"foo": "is a fish", "bar": "\\"as well\\"_edge"}'

def test_parse_dict_header_additional_07_edge_string_value():
    result = parse_dict_header(value='edge')
    assert type(result).__name__ == 'dict'

def test_parse_dict_header_additional_08_edge_string_value():
    result = parse_dict_header(value='test')
    assert type(result).__name__ == 'dict'

def test_parse_dict_header_additional_09_edge_string_value():
    result = parse_dict_header(value='unknown')
    assert type(result).__name__ == 'dict'

def test_parse_dict_header_additional_10_edge_string_value():
    result = parse_dict_header(value='x')
    assert type(result).__name__ == 'dict'
