import pytest

from black.trans import is_expression_chained
from blib2to3.pgen2 import token
from blib2to3.pytree import Leaf


def L(t, v=""):
    return Leaf(t, v)


NAME = lambda: L(token.NAME, "foo")
DOT = lambda: L(token.DOT, ".")
LPAR = lambda: L(token.LPAR, "(")
RPAR = lambda: L(token.RPAR, ")")
LSQB = lambda: L(token.LSQB, "[")
RSQB = lambda: L(token.RSQB, "]")


def test_empty_list_is_chained():
    assert is_expression_chained([]) is True


def test_single_leaf_is_chained():
    assert is_expression_chained([NAME()]) is True


def test_name_then_dot():
    assert is_expression_chained([NAME(), DOT()]) is True


def test_name_then_name():
    assert is_expression_chained([NAME(), NAME()]) is False


def test_name_then_lpar():
    assert is_expression_chained([NAME(), LPAR()]) is False


@pytest.mark.parametrize("past", [RPAR, RSQB])
@pytest.mark.parametrize("cur", [RPAR, RSQB])
def test_closing_then_closing(past, cur):
    assert is_expression_chained([past(), cur()]) is True


@pytest.mark.parametrize("past", [RPAR, RSQB])
def test_closing_then_dot(past):
    assert is_expression_chained([past(), DOT()]) is False


@pytest.mark.parametrize("past", [LPAR, LSQB])
@pytest.mark.parametrize("cur", [NAME, LPAR, LSQB])
def test_opening_then_allowed(past, cur):
    assert is_expression_chained([past(), cur()]) is True


@pytest.mark.parametrize("past", [LPAR, LSQB])
def test_opening_then_dot(past):
    assert is_expression_chained([past(), DOT()]) is False


def test_dot_then_name_false():
    assert is_expression_chained([DOT(), NAME()]) is False


def test_number_then_dot_false():
    assert is_expression_chained([L(token.NUMBER, "1"), DOT()]) is False


def test_only_last_two_considered():
    leaves = [NAME(), NAME(), NAME(), DOT()]
    assert is_expression_chained(leaves) is True


def test_invalid_elements_raise():
    with pytest.raises(AttributeError):
        is_expression_chained([object(), object()])
