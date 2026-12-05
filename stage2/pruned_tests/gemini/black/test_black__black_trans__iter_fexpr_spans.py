import pytest

from black.trans import iter_fexpr_spans


def test_iter_fexpr_spans_basic_expressions():
    text = "user={user!r}, count={len(items)}"
    spans = list(iter_fexpr_spans(text))

    assert spans == [(5, 13), (22, 33)]
    assert [text[start:end] for start, end in spans] == ["{user!r}", "{len(items)}"]


def test_iter_fexpr_spans_nested_dicts_and_sets():
    text = "mapping={{'k': {1, 2}}}"
    # Outer {{ is an escaped literal brace outside an expression, followed by {'k': {1, 2}}
    spans = list(iter_fexpr_spans(text))

    assert spans == [(9, 22)]
    assert text[9:22] == "{'k': {1, 2}}"


def test_iter_fexpr_spans_quoted_strings_with_braces_in_expr():
    text = """msg={"brace } inside"} end"""
    spans = list(iter_fexpr_spans(text))

    assert spans == [(4, 23)]
    assert text[4:23] == """{"brace } inside"}"""


def test_iter_fexpr_spans_triple_quoted_strings_with_braces_in_expr():
    text = 'expr="""{not_closed}""" after={1}'
    spans = list(iter_fexpr_spans(text))

    assert spans == [(5, 24), (31, 34)]


def test_iter_fexpr_spans_empty_and_unmatched_braces():
    assert list(iter_fexpr_spans("")) == []
    assert list(iter_fexpr_spans("plain string")) == []
    assert list(iter_fexpr_spans("}}}}{{")) == []
    assert list(iter_fexpr_spans("valid={1} dangling={2")) == [(6, 10)]


def test_iter_fexpr_spans_unclosed_quote_inside_expr():
    text = "start={'unclosed brace }"
    assert list(iter_fexpr_spans(text)) == []


def test_iter_fexpr_spans_invalid_input_raises_type_error():
    with pytest.raises(TypeError):
        list(iter_fexpr_spans(12345))  # type: ignore[arg-type]
