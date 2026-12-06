import pytest
from httpx._utils import unquote


def test_unquote_double_quoted_string():
    assert unquote('"hello"') == "hello"














def test_unquote_leading_quote_only_unchanged():
    assert unquote('"hello') == '"hello'


def test_unquote_trailing_quote_only_unchanged():
    assert unquote('hello"') == 'hello"'






def test_unquote_whitespace_outside_quotes_unchanged():
    assert unquote(' "hello" ') == ' "hello" '


def test_unquote_single_character():
    assert unquote("a") == "a"






def test_unquote_returns_same_object_when_not_quoted():
    value = "plain"
    assert unquote(value) is value


def test_unquote_empty_string_raises_index_error():
    with pytest.raises(IndexError):
        unquote("")


def test_unquote_none_raises_type_error():
    with pytest.raises(TypeError):
        unquote(None)


def test_unquote_int_raises_type_error():
    with pytest.raises(TypeError):
        unquote(5)
