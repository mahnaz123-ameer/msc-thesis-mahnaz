import pytest
from requests.utils import parse_dict_header


def test_parse_dict_header_normal():
    res = parse_dict_header('foo="is a fish", bar="as well", baz=plain')
    assert res == {"foo": "is a fish", "bar": "as well", "baz": "plain"}


def test_parse_dict_header_key_without_value():
    assert parse_dict_header("key_without_value") == {"key_without_value": None}


def test_parse_dict_header_empty_and_escaped_quotes():
    assert parse_dict_header("") == {}
    res = parse_dict_header('a="hello \"world\""')
    assert res == {"a": 'hello "world"'}


def test_parse_dict_header_value_with_equals():
    res = parse_dict_header('token="abc==def"')
    assert res == {"token": "abc==def"}


def test_parse_dict_header_invalid_type():
    with pytest.raises(TypeError):
        parse_dict_header(None)
