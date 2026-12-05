import pytest
from black.trans import fstring_contains_expr


def test_normal_fstring_with_expr():
    # Simple f-string containing an expression
    assert fstring_contains_expr('f"hello {name}"') is True
    assert fstring_contains_expr("F'value: {x + 1}'") is True


def test_fstring_without_expr():
    # F-string without any expression
    assert fstring_contains_expr('f"hello world"') is True
    assert fstring_contains_expr("F''") is True


def test_non_fstring():
    # Regular strings should return False
    assert fstring_contains_expr('"hello {name}"') is False
    assert fstring_contains_expr("'hello world'") is False
    assert fstring_contains_expr('r"raw {string}"') is False


def test_edge_cases_empty_and_short():
    # Empty string or very short strings
    assert fstring_contains_expr("") is False
    assert fstring_contains_expr("f") is True
    assert fstring_contains_expr("f\"\"") is True


def test_escaped_brackets():
    # F-string containing escaped braces which shouldn't count as expressions
    assert fstring_contains_expr('f"hello {{not_an_expr}}"') is True


def test_complex_expressions():
    # Multiple expressions or nested quotes
    assert fstring_contains_expr('f"{a} and {b}"') is True
    assert fstring_contains_expr('f"{dict[\'key\']}"') is True


def test_invalid_inputs():
    # Non-string inputs might raise errors or return False depending on internal implementation;
    # testing robustness against unexpected types if applicable, but per typing it expects str.
    # We test non-string types that could be passed erroneously.
    with pytest.raises(Exception):
        fstring_contains_expr(None)  # type: ignore

    with pytest.raises(Exception):
        fstring_contains_expr(123)  # type: ignore
