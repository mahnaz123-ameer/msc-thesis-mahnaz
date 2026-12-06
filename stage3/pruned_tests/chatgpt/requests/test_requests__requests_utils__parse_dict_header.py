from requests.utils import parse_dict_header
import json
import pytest


def test_parse_dict_header_01_normal_example():
    result = parse_dict_header(value='foo="is a fish", bar="as well"')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"foo": "is a fish", "bar": "as well"}'




def test_parse_dict_header_05_none_input_value():
    with pytest.raises(TypeError):
        parse_dict_header(value=None)


def test_parse_dict_header_additional_07_edge_string_value():
    result = parse_dict_header(value='edge')
    assert type(result).__name__ == 'dict'



