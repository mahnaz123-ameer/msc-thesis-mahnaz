import pytest
from requests.utils import parse_list_header


def test_docstring_example():
    assert parse_list_header('token, "quoted value"') == ["token", "quoted value"]


def test_simple_list():
    assert parse_list_header("a, b, c") == ["a", "b", "c"]


def test_no_spaces():
    assert parse_list_header("a,b,c") == ["a", "b", "c"]


def test_single_item():
    assert parse_list_header("gzip") == ["gzip"]


def test_empty_string():
    assert parse_list_header("") == []


def test_quoted_value_with_comma():
    assert parse_list_header('"a, b", c') == ["a, b", "c"]


def test_duplicates_preserved():
    assert parse_list_header("a, a, b") == ["a", "a", "b"]


def test_case_preserved():
    assert parse_list_header("Foo, foo") == ["Foo", "foo"]


def test_escaped_quote_inside_quoted():
    assert parse_list_header(r'"say \"hi\""') == ['say "hi"']


def test_return_type_is_list():
    assert type(parse_list_header("a")) is list


def test_non_string_raises():
    with pytest.raises(TypeError):
        parse_list_header(None)
