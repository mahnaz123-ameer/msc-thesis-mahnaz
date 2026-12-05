from requests.utils import parse_list_header
import json
import pytest


def test_parse_list_header_01_normal_example():
    result = parse_list_header(value='hello')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["hello"]'

def test_parse_list_header_02_empty_string_value():
    result = parse_list_header(value='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_parse_list_header_03_missing_value_value():
    result = parse_list_header(value='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["__missing__"]'

def test_parse_list_header_04_none_input_value():
    with pytest.raises(TypeError):
        parse_list_header(value=None)

def test_parse_list_header_05_alternate_value_value():
    result = parse_list_header(value='hello_edge')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["hello_edge"]'

def test_parse_list_header_additional_06_edge_string_value():
    result = parse_list_header(value='edge')
    assert type(result).__name__ == 'list'

def test_parse_list_header_additional_07_edge_string_value():
    result = parse_list_header(value='test')
    assert type(result).__name__ == 'list'

def test_parse_list_header_additional_08_edge_string_value():
    result = parse_list_header(value='unknown')
    assert type(result).__name__ == 'list'

def test_parse_list_header_additional_09_edge_string_value():
    result = parse_list_header(value='x')
    assert type(result).__name__ == 'list'

def test_parse_list_header_additional_10_edge_string_value():
    result = parse_list_header(value='A1')
    assert type(result).__name__ == 'list'
