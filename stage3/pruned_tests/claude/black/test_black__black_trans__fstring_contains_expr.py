import pytest

from black.trans import fstring_contains_expr


def test_simple_expression():
    assert fstring_contains_expr('f"{x}"') is True












def test_nested_braces_expression():
    assert fstring_contains_expr('f"{d[\'k\']}"') is True
    assert fstring_contains_expr('f"{ {1: 2}[1] }"') is True






def test_returns_bool():
    assert isinstance(fstring_contains_expr('f"{x}"'), bool)


def test_none_raises():
    with pytest.raises(TypeError):
        fstring_contains_expr(None)
