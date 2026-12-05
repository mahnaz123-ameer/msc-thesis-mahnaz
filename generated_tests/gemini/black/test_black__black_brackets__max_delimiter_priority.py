import pytest
from blib2to3.pgen2 import token
from blib2to3.pytree import Leaf, Node
from black.brackets import max_delimiter_priority
from black.brackets import (
    COMMA_PRIORITY,
    DOT_PRIORITY,
    STRING_PRIORITY,
)


def test_max_delimiter_priority_empty_list():
    assert max_delimiter_priority([]) == 0


def test_max_delimiter_priority_no_delimiters():
    children = [Leaf(token.NAME, "x"), Leaf(token.EQUAL, "="), Leaf(token.NUMBER, "1")]
    assert max_delimiter_priority(children) == 0


def test_max_delimiter_priority_comma():
    children = [Leaf(token.NAME, "a"), Leaf(token.COMMA, ","), Leaf(token.NAME, "b")]
    assert max_delimiter_priority(children) == COMMA_PRIORITY


def test_max_delimiter_priority_dot_vs_comma():
    children = [
        Leaf(token.NAME, "obj"),
        Leaf(token.DOT, "."),
        Leaf(token.NAME, "attr"),
        Leaf(token.COMMA, ","),
    ]
    assert max_delimiter_priority(children) == max(DOT_PRIORITY, COMMA_PRIORITY)


def test_max_delimiter_priority_string_priority():
    children = [Leaf(token.STRING, "'hello'"), Leaf(token.STRING, "'world'")]
    assert max_delimiter_priority(children) >= STRING_PRIORITY


def test_max_delimiter_priority_ignores_nested_node_delimiters():
    inner = Node(256, [Leaf(token.LPAR, "("), Leaf(token.COMMA, ","), Leaf(token.RPAR, ")")])
    children = [inner, Leaf(token.NAME, "x")]
    assert max_delimiter_priority(children) == 0


def test_max_delimiter_priority_invalid_input():
    with pytest.raises(TypeError):
        max_delimiter_priority(None)  # type: ignore[arg-type]
