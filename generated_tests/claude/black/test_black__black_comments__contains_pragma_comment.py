import pytest

from black.comments import contains_pragma_comment
from blib2to3.pgen2 import token
from blib2to3.pytree import Leaf


def _c(v):
    return Leaf(token.COMMENT, v)


def test_empty_list_false():
    assert contains_pragma_comment([]) is False


@pytest.mark.parametrize(
    "value",
    ["# type: int", "# type: ignore", "# noqa", "# noqa: E501", "# pylint: disable=foo"],
)
def test_pragma_detected(value):
    assert contains_pragma_comment([_c(value)]) is True


@pytest.mark.parametrize(
    "value",
    ["# regular", "#type: int", "#noqa", "# Type: int", "# NOQA", "# pylint disable", "x # noqa"],
)
def test_non_pragma_not_detected(value):
    assert contains_pragma_comment([_c(value)]) is False


def test_pragma_among_others():
    comments = [_c("# hello"), _c("# world"), _c("# noqa")]
    assert contains_pragma_comment(comments) is True


def test_all_regular_comments():
    comments = [_c("# a"), _c("# b")]
    assert contains_pragma_comment(comments) is False


def test_noqa_prefix_matches_longer():
    assert contains_pragma_comment([_c("# noqawhatever")]) is True


def test_accepts_any_object_with_value():
    class Fake:
        value = "# pylint: skip"

    assert contains_pragma_comment([Fake()]) is True


def test_object_without_value_raises():
    with pytest.raises(AttributeError):
        contains_pragma_comment([object()])


def test_none_list_raises():
    with pytest.raises(TypeError):
        contains_pragma_comment(None)
