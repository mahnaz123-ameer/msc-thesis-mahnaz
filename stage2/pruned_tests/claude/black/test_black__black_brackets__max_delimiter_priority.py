import pytest

from black.brackets import max_delimiter_priority
from black.brackets import COMMA_PRIORITY
from blib2to3.pgen2 import token
from blib2to3.pytree import Leaf


def _name(v):
    return Leaf(token.NAME, v)


def _comma():
    return Leaf(token.COMMA, ",")


def test_empty_list_returns_zero():
    assert max_delimiter_priority([]) == 0


def test_single_name_returns_zero():
    assert max_delimiter_priority([_name("a")]) == 0


def test_names_without_delimiters_return_zero():
    assert max_delimiter_priority([_name("a"), _name("b")]) == 0


def test_comma_separated_returns_comma_priority():
    leaves = [_name("a"), _comma(), _name("b")]
    assert max_delimiter_priority(leaves) == COMMA_PRIORITY


def test_multiple_commas_returns_comma_priority():
    leaves = [_name("a"), _comma(), _name("b"), _comma(), _name("c")]
    assert max_delimiter_priority(leaves) == COMMA_PRIORITY


def test_trailing_comma_counts():
    leaves = [_name("a"), _comma()]
    assert max_delimiter_priority(leaves) == COMMA_PRIORITY


def test_comma_inside_brackets_not_top_level():
    leaves = [
        Leaf(token.LPAR, "("),
        _name("a"),
        _comma(),
        _name("b"),
        Leaf(token.RPAR, ")"),
    ]
    assert max_delimiter_priority(leaves) == 0


def test_returns_int():
    assert isinstance(max_delimiter_priority([_name("x")]), int)


def test_comment_leaf_ignored():
    leaves = [_name("a"), Leaf(token.COMMENT, "# hi")]
    assert max_delimiter_priority(leaves) == 0


def test_comma_priority_is_positive():
    assert COMMA_PRIORITY > 0


def test_invalid_children_raises():
    with pytest.raises((AttributeError, TypeError)):
        max_delimiter_priority([object()])
