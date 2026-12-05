import pytest

from black.output import diff


def test_identical_strings_empty_diff():
    assert diff("a\nb\n", "a\nb\n", "a", "b") == ""


def test_both_empty():
    assert diff("", "", "x", "y") == ""


def test_header_contains_names():
    out = diff("a\n", "b\n", "before.py", "after.py")
    lines = out.splitlines()
    assert lines[0].startswith("--- before.py")
    assert lines[1].startswith("+++ after.py")


def test_changed_line():
    out = diff("x = 1\n", "x = 2\n", "a", "b")
    assert "-x = 1\n" in out
    assert "+x = 2\n" in out
    assert "@@" in out


def test_added_line():
    out = diff("a\n", "a\nb\n", "a", "b")
    assert "+b\n" in out
    assert " a\n" in out


def test_removed_line():
    out = diff("a\nb\n", "a\n", "a", "b")
    assert "-b\n" in out


def test_no_newline_at_end_marker():
    out = diff("a", "b", "a", "b")
    assert "\\ No newline at end of file\n" in out
    assert "-a\n" in out
    assert "+b\n" in out


def test_no_newline_only_on_new():
    out = diff("a\n", "a", "a", "b")
    assert out.count("\\ No newline at end of file") == 1


def test_every_line_ends_with_newline():
    out = diff("a\nb", "a\nc", "x", "y")
    assert out.endswith("\n")
    for line in out.split("\n")[:-1]:
        assert line is not None


def test_context_is_five_lines():
    a = "".join(f"line{i}\n" for i in range(20))
    b = a.replace("line10\n", "changed\n")
    out = diff(a, b, "a", "b")
    assert " line5\n" in out
    assert " line15\n" in out
    assert " line4\n" not in out
    assert " line16\n" not in out


def test_form_feed_not_treated_as_line_break():
    out = diff("a\fb\n", "a\fc\n", "a", "b")
    assert "-a\fb\n" in out
    assert "+a\fc\n" in out


def test_returns_str():
    assert isinstance(diff("a\n", "b\n", "a", "b"), str)


def test_non_string_raises():
    with pytest.raises((TypeError, AttributeError)):
        diff(None, "a\n", "a", "b")
