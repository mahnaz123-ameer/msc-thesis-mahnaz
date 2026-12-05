import pytest
from httpx._utils import unquote


def test_unquote_double_quoted_string():
    assert unquote('"hello"') == "hello"


def test_unquote_unquoted_string_unchanged():
    assert unquote("hello") == "hello"


def test_unquote_quoted_with_spaces():
    assert unquote('"hello world"') == "hello world"


def test_unquote_empty_quotes():
    assert unquote('""') == ""


def test_unquote_single_double_quote_char():
    # value[0] and value[-1] are the same '"' character, so it is stripped.
    assert unquote('"') == ""


def test_unquote_only_removes_one_layer():
    assert unquote('""hello""') == '"hello"'


def test_unquote_inner_quotes_preserved():
    assert unquote('"say "hi""') == 'say "hi"'


def test_unquote_leading_quote_only_unchanged():
    assert unquote('"hello') == '"hello'


def test_unquote_trailing_quote_only_unchanged():
    assert unquote('hello"') == 'hello"'


def test_unquote_single_quotes_unchanged():
    assert unquote("'hello'") == "'hello'"


def test_unquote_mixed_quotes_unchanged():
    assert unquote("\"hello'") == "\"hello'"


def test_unquote_whitespace_outside_quotes_unchanged():
    assert unquote(' "hello" ') == ' "hello" '


def test_unquote_single_character():
    assert unquote("a") == "a"


def test_unquote_typical_header_param():
    assert unquote('"attachment; filename=a.txt"') == "attachment; filename=a.txt"


def test_unquote_unicode():
    assert unquote('"café"') == "café"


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
