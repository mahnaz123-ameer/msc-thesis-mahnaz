from requests.utils import parse_list_header
import json
import pytest




def test_parse_list_header_03_missing_value_value():
    result = parse_list_header(value='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["__missing__"]'

def test_parse_list_header_04_none_input_value():
    with pytest.raises(TypeError):
        parse_list_header(value=None)


def test_parse_list_header_additional_06_edge_string_value():
    result = parse_list_header(value='edge')
    assert type(result).__name__ == 'list'




