from requests.utils import parse_header_links
import json
import pytest


def test_parse_header_links_01_normal_example():
    result = parse_header_links(value='<http:/.../front.jpeg>; rel=front; type="image/jpeg"')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[{"url": "http:/.../front.jpeg", "rel": "front", "type": "image/jpeg"}]'

def test_parse_header_links_02_example_value():
    result = parse_header_links(value='hello')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[{"url": "hello"}]'

def test_parse_header_links_03_empty_string_value():
    result = parse_header_links(value='')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_parse_header_links_04_missing_value_value():
    result = parse_header_links(value='__missing__')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[{"url": "__missing__"}]'

def test_parse_header_links_05_none_input_value():
    with pytest.raises(AttributeError):
        parse_header_links(value=None)

def test_parse_header_links_06_alternate_value_value():
    result = parse_header_links(value='<http:/.../front.jpeg>; rel=front; type="image/jpeg"_edge')
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[{"url": "http:/.../front.jpeg", "rel": "front", "type": "image/jpeg\\"_edge"}]'

def test_parse_header_links_additional_07_edge_string_value():
    result = parse_header_links(value='edge')
    assert type(result).__name__ == 'list'

def test_parse_header_links_additional_08_edge_string_value():
    result = parse_header_links(value='test')
    assert type(result).__name__ == 'list'

def test_parse_header_links_additional_09_edge_string_value():
    result = parse_header_links(value='unknown')
    assert type(result).__name__ == 'list'

def test_parse_header_links_additional_10_edge_string_value():
    result = parse_header_links(value='x')
    assert type(result).__name__ == 'list'
