import pytest
from blib2to3.pgen2 import token
from blib2to3.pytree import Leaf
from black.comments import contains_pragma_comment


def test_contains_pragma_comment_empty():
    assert contains_pragma_comment([]) is False


def test_contains_pragma_comment_type_ignore():
    comments = [Leaf(token.COMMENT, "# type: ignore")]
    assert contains_pragma_comment(comments) is True


def test_contains_pragma_comment_noqa():
    comments = [Leaf(token.COMMENT, "# noqa: E501")]
    assert contains_pragma_comment(comments) is True


def test_contains_pragma_comment_pylint():
    comments = [Leaf(token.COMMENT, "# pylint: disable=unused-argument")]
    assert contains_pragma_comment(comments) is True


def test_contains_pragma_comment_mixed_comments():
    comments = [
        Leaf(token.COMMENT, "# normal comment"),
        Leaf(token.COMMENT, "# noqa"),
    ]
    assert contains_pragma_comment(comments) is True


def test_contains_pragma_comment_non_pragma():
    comments = [
        Leaf(token.COMMENT, "# fmt: off"),
        Leaf(token.COMMENT, "# TODO: fix"),
    ]
    assert contains_pragma_comment(comments) is False


def test_contains_pragma_comment_invalid_input():
    with pytest.raises(TypeError):
        contains_pragma_comment(None)  # type: ignore[arg-type]
