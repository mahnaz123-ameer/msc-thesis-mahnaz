import pytest
from blib2to3.pgen2 import token
from blib2to3.pytree import Leaf
from black.trans import is_expression_chained


def test_is_expression_chained_less_than_two_leaves():
    assert is_expression_chained([]) is True
    assert is_expression_chained([Leaf(token.NAME, "foo")]) is True


def test_is_expression_chained_name_then_dot():
    leaves = [Leaf(token.NAME, "foo"), Leaf(token.DOT, ".")]
    assert is_expression_chained(leaves) is True


def test_is_expression_chained_name_then_non_dot():
    leaves = [Leaf(token.NAME, "foo"), Leaf(token.PLUS, "+")]
    assert is_expression_chained(leaves) is False


def test_is_expression_chained_rpar_then_rpar_or_rsqb():
    assert is_expression_chained([Leaf(token.RPAR, ")"), Leaf(token.RPAR, ")")]) is True
    assert is_expression_chained([Leaf(token.RPAR, ")"), Leaf(token.RSQB, "]")]) is True
    assert is_expression_chained([Leaf(token.RSQB, "]"), Leaf(token.NAME, "x")]) is False


def test_is_expression_chained_lpar_then_name_or_bracket():
    assert is_expression_chained([Leaf(token.LPAR, "("), Leaf(token.NAME, "x")]) is True
    assert is_expression_chained([Leaf(token.LSQB, "["), Leaf(token.LPAR, "(")]) is True
    assert is_expression_chained([Leaf(token.LPAR, "("), Leaf(token.DOT, ".")]) is False


def test_is_expression_chained_other_past_leaf():
    assert is_expression_chained([Leaf(token.DOT, "."), Leaf(token.NAME, "bar")]) is False


def test_is_expression_chained_invalid_input():
    with pytest.raises(TypeError):
        is_expression_chained(None)  # type: ignore[arg-type]
