import pytest
from httpx._utils import unquote


def test_unquote_with_quotes():
    # Normal case: string enclosed in double quotes
    assert unquote('"hello"') == 'hello'




def test_unquote_single_quote_edge_case():
    # Edge case: string with only one quote (length 1)
    assert unquote('"') == '"'


def test_unquote_mismatched_quotes():
    # Edge case: starts with quote, ends with different character
    assert unquote('"hello') == '"hello'
    assert unquote('hello"') == 'hello"'


def test_unquote_empty_string():
    # Edge case: empty string
    assert unquote('') == ''




