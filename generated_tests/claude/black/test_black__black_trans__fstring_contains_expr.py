import pytest

from black.trans import fstring_contains_expr


def test_simple_expression():
    assert fstring_contains_expr('f"{x}"') is True


def test_expression_in_text():
    assert fstring_contains_expr('f"hello {name}!"') is True


def test_no_braces():
    assert fstring_contains_expr('f"hello"') is False


def test_escaped_braces_only():
    assert fstring_contains_expr('f"{{not an expr}}"') is False


def test_escaped_and_real_expression():
    assert fstring_contains_expr('f"{{a}} {b}"') is True


def test_expression_with_format_spec():
    assert fstring_contains_expr('f"{value:>10}"') is True


def test_nested_braces_expression():
    assert fstring_contains_expr('f"{d[\'k\']}"') is True
    assert fstring_contains_expr('f"{ {1: 2}[1] }"') is True


def test_empty_string():
    assert fstring_contains_expr("") is False


def test_plain_braces_without_prefix_still_detected():
    # The function only scans for braces; it does not check the prefix.
    assert fstring_contains_expr('"{x}"') is True


def test_returns_bool():
    assert isinstance(fstring_contains_expr('f"{x}"'), bool)


def test_none_raises():
    with pytest.raises(TypeError):
        fstring_contains_expr(None)
