import re

import pytest

from black import re_compile_maybe_verbose


def test_returns_compiled_pattern():
    p = re_compile_maybe_verbose(r"\d+")
    assert isinstance(p, re.Pattern)
    assert p.match("123")


def test_single_line_not_verbose():
    p = re_compile_maybe_verbose("a b")
    assert not (p.flags & re.VERBOSE)
    assert p.pattern == "a b"
    assert p.match("a b")
    assert not p.match("ab")


def test_multiline_uses_verbose_mode():
    regex = "a\n b"
    p = re_compile_maybe_verbose(regex)
    assert p.flags & re.VERBOSE
    assert p.pattern == "(?x)" + regex
    assert p.match("ab")


def test_verbose_mode_allows_comments():
    regex = """
    \\d+   # digits
    \\.py  # extension
    """
    p = re_compile_maybe_verbose(regex)
    assert p.search("123.py")


def test_typical_exclude_pattern():
    p = re_compile_maybe_verbose(r"/(\.git|\.venv|build)/")
    assert p.search("/project/.git/config")
    assert not p.search("/project/src/main.py")


def test_empty_regex_matches_everything():
    p = re_compile_maybe_verbose("")
    assert p.match("anything")


def test_only_newline():
    p = re_compile_maybe_verbose("\n")
    assert p.flags & re.VERBOSE
    assert p.match("")


def test_invalid_regex_raises():
    with pytest.raises(re.error):
        re_compile_maybe_verbose("(unclosed")


def test_invalid_multiline_regex_raises():
    with pytest.raises(re.error):
        re_compile_maybe_verbose("[abc\n")


def test_non_string_raises_type_error():
    with pytest.raises(TypeError):
        re_compile_maybe_verbose(None)
