import pytest

from black.comments import contains_fmt_directive


@pytest.mark.parametrize(
    "line",
    ["# fmt: off",     ],
)
def test_single_directive_detected(line):
    assert contains_fmt_directive(line) is True








def test_multiple_comments_directive_first():
    assert contains_fmt_directive("# fmt: skip # noqa") is True








def test_narrowed_directives_match():
    assert contains_fmt_directive("# fmt: skip", {"# fmt: skip"}) is True




def test_empty_directive_set():
    assert contains_fmt_directive("# fmt: off", set()) is False




def test_directive_text_without_hash_not_detected():
    assert contains_fmt_directive("fmt: off") is False




def test_returns_bool():
    assert isinstance(contains_fmt_directive("# x"), bool)


def test_non_string_raises():
    with pytest.raises((AttributeError, TypeError)):
        contains_fmt_directive(None)
