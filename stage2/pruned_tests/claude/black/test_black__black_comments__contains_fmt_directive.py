import pytest

from black.comments import contains_fmt_directive


@pytest.mark.parametrize(
    "line",
    ["# fmt: off", "# fmt: on", "# fmt: skip", "# fmt:off", "# fmt:on", "# fmt:skip"],
)
def test_single_directive_detected(line):
    assert contains_fmt_directive(line) is True


@pytest.mark.parametrize("line", ["# yapf: disable", "# yapf: enable"])
def test_yapf_directives_detected(line):
    assert contains_fmt_directive(line) is True


@pytest.mark.parametrize(
    "line", ["# hello", "# fmt", "# fmt: offline", "", "#", "# type: int"]
)
def test_non_directive_not_detected(line):
    assert contains_fmt_directive(line) is False


def test_multiple_comments_with_directive():
    assert contains_fmt_directive("# foo # fmt: skip") is True


def test_multiple_comments_directive_first():
    assert contains_fmt_directive("# fmt: skip # noqa") is True


def test_multiple_comments_without_directive():
    assert contains_fmt_directive("# foo # bar # baz") is False


def test_semicolon_list_with_directive():
    assert contains_fmt_directive("# noqa; fmt: skip") is True


def test_semicolon_list_without_directive():
    assert contains_fmt_directive("# foo; bar") is False


def test_narrowed_directives_match():
    assert contains_fmt_directive("# fmt: skip", {"# fmt: skip"}) is True


def test_narrowed_directives_exclude_others():
    assert contains_fmt_directive("# fmt: off", {"# fmt: skip"}) is False


def test_empty_directive_set():
    assert contains_fmt_directive("# fmt: off", set()) is False


def test_extra_whitespace_in_multi_comment_is_stripped():
    assert contains_fmt_directive("# foo #   fmt: skip   ") is True


def test_directive_text_without_hash_not_detected():
    assert contains_fmt_directive("fmt: off") is False


def test_case_sensitive():
    assert contains_fmt_directive("# FMT: OFF") is False


def test_returns_bool():
    assert isinstance(contains_fmt_directive("# x"), bool)


def test_non_string_raises():
    with pytest.raises((AttributeError, TypeError)):
        contains_fmt_directive(None)
