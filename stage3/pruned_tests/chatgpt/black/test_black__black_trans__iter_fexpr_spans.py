import pytest

from black.trans import iter_fexpr_spans


def test_empty_string():
    assert list(iter_fexpr_spans("")) == []


def test_string_without_braces():
    assert list(iter_fexpr_spans("hello world")) == []






def test_multiple_expressions():
    s = "f'{name} is {age} years old'"
    assert list(iter_fexpr_spans(s)) == [(2, 8), (12, 17)]






def test_adjacent_expressions():
    s = "f'{a}{b}{c}'"
    assert list(iter_fexpr_spans(s)) == [(2, 5), (5, 8), (8, 11)]




def test_multiple_nested_braces():
    s = "f'{func({\"key\": {\"nested\": 1}})}'"
    assert list(iter_fexpr_spans(s)) == [(2, 32)]


def test_nested_braces_yield_only_outermost_span():
    s = "{outer {inner} outer}"
    assert list(iter_fexpr_spans(s)) == [(0, 21)]




def test_escaped_braces_before_expression():
    s = "f'{{literal}} {value}'"
    assert list(iter_fexpr_spans(s)) == [(14, 21)]




def test_multiple_escaped_brace_pairs():
    s = "f'{{first}} {{second}}'"
    assert list(iter_fexpr_spans(s)) == []








def test_multiple_unmatched_opening_braces():
    s = "{{{"
    assert list(iter_fexpr_spans(s)) == []




def test_empty_expression():
    s = "f'{}'"
    assert list(iter_fexpr_spans(s)) == [(2, 4)]








def test_expression_containing_string_with_braces():
    s = """f'{"{not an expression}"}'"""
    assert list(iter_fexpr_spans(s)) == [(2, 25)]


def test_expression_containing_string_with_single_quote():
    s = """f'{"it's a test"}'"""
    assert list(iter_fexpr_spans(s)) == [(2, 18)]


def test_expression_containing_empty_string():
    s = """f'{func("")}'"""
    assert list(iter_fexpr_spans(s)) == [(2, 12)]


def test_expression_containing_triple_single_quoted_string():
    s = "f'{" + "'''hello {world}'''" + "}'"
    assert list(iter_fexpr_spans(s)) == [(2, len(s))]


def test_expression_containing_triple_double_quoted_string():
    s = "f'{" + '"""hello {world}"""' + "}'"
    assert list(iter_fexpr_spans(s)) == [(2, len(s))]
















def test_expression_with_multiline_content():
    s = "f'{(\n    value + 1\n)}'"
    assert list(iter_fexpr_spans(s)) == [(2, 20)]


def test_expression_with_unicode_characters():
    s = "f'{名前} привет {世界}'"
    assert list(iter_fexpr_spans(s)) == [(2, 6), (14, 18)]




def test_nested_unmatched_opening_brace():
    s = "f'{func({value})'"
    assert list(iter_fexpr_spans(s)) == []
























