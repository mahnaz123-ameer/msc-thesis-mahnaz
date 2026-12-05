import pytest

from black.strings import fix_multiline_docstring


P = "    "  # typical prefix (indentation of the docstring's body)


# ---------- Normal cases ----------

def test_dedents_and_reindents_body():
    doc = "Summary.\n\n        Details here.\n        More details.\n        "
    assert fix_multiline_docstring(doc, P) == (
        "Summary.\n\n    Details here.\n    More details.\n    "
    )


def test_relative_indentation_preserved():
    doc = "Summary.\n    a\n        b\n    c"
    assert fix_multiline_docstring(doc, P) == "Summary.\n    a\n        b\n    c"


def test_first_line_is_stripped():
    doc = "   Summary.   \n  body"
    assert fix_multiline_docstring(doc, "") == "Summary.\nbody"


def test_first_line_does_not_affect_indent():
    doc = "Summary.\n        body"
    assert fix_multiline_docstring(doc, "") == "Summary.\nbody"


def test_empty_prefix():
    doc = "Summary.\n    a\n      b"
    assert fix_multiline_docstring(doc, "") == "Summary.\na\n  b"


def test_custom_prefix():
    doc = "Summary.\n  a\n  b"
    assert fix_multiline_docstring(doc, ">>") == "Summary.\n>>a\n>>b"


def test_trailing_whitespace_removed_from_lines():
    doc = "Summary.   \n    body   \n    end"
    assert fix_multiline_docstring(doc, "") == "Summary.\nbody\nend"


def test_minimum_indent_used():
    doc = "Summary.\n      deep\n  shallow\n    middle"
    assert fix_multiline_docstring(doc, "") == "Summary.\n    deep\nshallow\n  middle"


def test_body_less_indented_than_prefix():
    doc = "Summary.\nbody"
    assert fix_multiline_docstring(doc, P) == "Summary.\n    body"


# ---------- Blank lines ----------

def test_blank_interior_lines_have_no_prefix():
    doc = "Summary.\n\n    body\n\n    more"
    assert fix_multiline_docstring(doc, P) == "Summary.\n\n    body\n\n    more"


def test_whitespace_only_interior_lines_become_empty():
    doc = "Summary.\n      \n    body\n   \n    end"
    assert fix_multiline_docstring(doc, P) == "Summary.\n\n    body\n\n    end"


def test_last_line_keeps_prefix_even_when_blank():
    doc = "Summary.\n    body\n    "
    assert fix_multiline_docstring(doc, P) == "Summary.\n    body\n    "


def test_last_empty_line_gets_prefix():
    doc = "Summary.\n    body\n"
    assert fix_multiline_docstring(doc, P) == "Summary.\n    body\n    "


def test_whitespace_lines_ignored_for_indent():
    doc = "Summary.\n \n        body"
    assert fix_multiline_docstring(doc, "") == "Summary.\n\nbody"


def test_only_blank_lines_after_first_are_dropped():
    assert fix_multiline_docstring("Summary.\n   \n  ", P) == "Summary."


# ---------- Single line ----------

def test_single_line_is_stripped():
    assert fix_multiline_docstring("  only line  ", P) == "only line"


def test_single_line_without_whitespace_unchanged():
    assert fix_multiline_docstring("only", P) == "only"


def test_whitespace_only_docstring_becomes_empty():
    assert fix_multiline_docstring("   ", P) == ""


# ---------- Line endings ----------

def test_crlf_line_endings_normalized():
    doc = "Summary.\r\n    body\r\n    end"
    assert fix_multiline_docstring(doc, "") == "Summary.\nbody\nend"


def test_cr_line_endings_normalized():
    doc = "Summary.\r    body\r    end"
    assert fix_multiline_docstring(doc, "") == "Summary.\nbody\nend"


def test_form_feed_is_not_a_line_break():
    doc = "Summary.\n    a\x0cb"
    assert fix_multiline_docstring(doc, "") == "Summary.\na\x0cb"


# ---------- Tabs (no doctest) ----------

def test_leading_tabs_expanded_to_four_columns():
    doc = "Summary.\n\tbody\n\t\tnested"
    assert fix_multiline_docstring(doc, "") == "Summary.\nbody\n    nested"


def test_mixed_tab_and_spaces_indentation():
    doc = "Summary.\n\tbody\n    same"
    assert fix_multiline_docstring(doc, "") == "Summary.\nbody\nsame"


def test_inner_tabs_are_kept():
    doc = "Summary.\n    a\tb"
    assert fix_multiline_docstring(doc, "") == "Summary.\na\tb"


# ---------- Docstrings containing doctests ----------
# These cover the doctest-aware behaviour: whitespace is significant there.

def test_doctest_dedents_body():
    doc = "Summary.\n\n    >>> f()\n    1\n    "
    assert fix_multiline_docstring(doc, P) == "Summary.\n\n    >>> f()\n    1\n    "


def test_doctest_keeps_trailing_whitespace():
    doc = "Summary.\n    >>> print('a  ')\n    a  \n    "
    assert fix_multiline_docstring(doc, "") == "Summary.\n>>> print('a  ')\na  \n"


def test_doctest_first_line_only_left_stripped():
    doc = "  Summary.  \n    >>> x"
    assert fix_multiline_docstring(doc, "") == "Summary.  \n>>> x"


def test_doctest_whitespace_only_line_keeps_extra_spaces():
    doc = "Summary.\n    >>> x\n      \n    end"
    assert fix_multiline_docstring(doc, P) == "Summary.\n    >>> x\n      \n    end"


def test_doctest_blank_line_at_indent_becomes_empty():
    doc = "Summary.\n    >>> x\n    \n    end"
    assert fix_multiline_docstring(doc, P) == "Summary.\n    >>> x\n\n    end"


def test_doctest_with_tab_returned_unchanged():
    doc = "Summary.\n\t>>> f()\n\t1\n\t"
    assert fix_multiline_docstring(doc, P) is doc


def test_doctest_with_inner_tab_returned_unchanged():
    doc = "  Summary.  \n        >>> print('a\tb')\n        a\tb\n    "
    assert fix_multiline_docstring(doc, P) == doc


def test_tab_without_doctest_is_still_processed():
    doc = "Summary.\n\tbody"
    assert fix_multiline_docstring(doc, "") == "Summary.\nbody"


def test_doctest_marker_on_first_line_counts():
    doc = ">>> x = 1  \n    y  "
    assert fix_multiline_docstring(doc, "") == ">>> x = 1  \ny  "


def test_partial_marker_is_not_a_doctest():
    doc = "Summary.\n    >> x   "
    assert fix_multiline_docstring(doc, "") == "Summary.\n>> x"


def test_doctest_single_line_keeps_trailing_whitespace():
    assert fix_multiline_docstring("  >>> x  ", P) == ">>> x  "


# ---------- Return type and inputs ----------

def test_returns_string():
    assert isinstance(fix_multiline_docstring("a\n b", P), str)


def test_unicode_content():
    doc = "Résumé.\n    naïve café"
    assert fix_multiline_docstring(doc, "") == "Résumé.\nnaïve café"


def test_idempotent_on_already_fixed_docstring():
    doc = "Summary.\n\n    body\n      nested\n    "
    once = fix_multiline_docstring(doc, P)
    assert fix_multiline_docstring(once, P) == once


# ---------- Invalid inputs ----------

def test_empty_docstring_raises_assertion_error():
    with pytest.raises(AssertionError, match="cannot be empty"):
        fix_multiline_docstring("", P)


def test_none_docstring_raises():
    with pytest.raises((AssertionError, TypeError)):
        fix_multiline_docstring(None, P)


def test_bytes_docstring_raises_type_error():
    with pytest.raises(TypeError):
        fix_multiline_docstring(b"a\n b", P)


def test_none_prefix_raises_type_error():
    with pytest.raises(TypeError):
        fix_multiline_docstring("Summary.\n    body", None)


def test_missing_prefix_raises_type_error():
    with pytest.raises(TypeError):
        fix_multiline_docstring("Summary.\n    body")


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "doc, prefix, expected",
    [
        ("a", "", "a"),
        ("a\nb", "", "a\nb"),
        ("a\n  b", "  ", "a\n  b"),
        ("a\n\n  b", "  ", "a\n\n  b"),
        ("a\n  b\n  ", "  ", "a\n  b\n  "),
        ("  a  \n    b  \n      c  ", "", "a\nb\n  c"),
        ("a\n\tb\n\t\tc", "  ", "a\n  b\n      c"),
    ],
)
def test_docstring_table(doc, prefix, expected):
    assert fix_multiline_docstring(doc, prefix) == expected
