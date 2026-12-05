import pytest
from requests.utils import parse_list_header


def test_parse_list_header_normal():
    assert parse_list_header('token, "quoted value"') == ["token", "quoted value"]


def test_parse_list_header_quoted_comma_and_escapes():
    res = parse_list_header('"a, b", c, "d \"e\""')
    assert res == ["a, b", "c", 'd "e"']


def test_parse_list_header_empty():
    assert parse_list_header("") == []


def test_parse_list_header_invalid_type():
    with pytest.raises(TypeError):
        parse_list_header(None)
