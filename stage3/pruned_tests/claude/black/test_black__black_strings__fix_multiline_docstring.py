import pytest

from black.strings import fix_multiline_docstring


P = "    "  # typical prefix (indentation of the docstring's body)


# ---------- Normal cases ----------

def test_dedents_and_reindents_body():
    doc = "Summary.\n\n        Details here.\n        More details.\n        "
    assert fix_multiline_docstring(doc, P) == (
        "Summary.\n\n    Details here.\n    More details.\n    "
    )












def test_trailing_whitespace_removed_from_lines():
    doc = "Summary.   \n    body   \n    end"
    assert fix_multiline_docstring(doc, "") == "Summary.\nbody\nend"






# ---------- Blank lines ----------







def test_last_empty_line_gets_prefix():
    doc = "Summary.\n    body\n"
    assert fix_multiline_docstring(doc, P) == "Summary.\n    body\n    "


def test_whitespace_lines_ignored_for_indent():
    doc = "Summary.\n \n        body"
    assert fix_multiline_docstring(doc, "") == "Summary.\n\nbody"


def test_only_blank_lines_after_first_are_dropped():
    assert fix_multiline_docstring("Summary.\n   \n  ", P) == "Summary."


# ---------- Single line ----------







# ---------- Line endings ----------







# ---------- Tabs (no doctest) ----------







# ---------- Docstrings containing doctests ----------
# These cover the doctest-aware behaviour: whitespace is significant there.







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




def test_doctest_marker_on_first_line_counts():
    doc = ">>> x = 1  \n    y  "
    assert fix_multiline_docstring(doc, "") == ">>> x = 1  \ny  "




def test_doctest_single_line_keeps_trailing_whitespace():
    assert fix_multiline_docstring("  >>> x  ", P) == ">>> x  "


# ---------- Return type and inputs ----------

def test_returns_string():
    assert isinstance(fix_multiline_docstring("a\n b", P), str)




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
        
        
        
        ("a\n\n  b", "  ", "a\n\n  b"),
        ("a\n  b\n  ", "  ", "a\n  b\n  "),
        ("  a  \n    b  \n      c  ", "", "a\nb\n  c"),
        ("a\n\tb\n\t\tc", "  ", "a\n  b\n      c"),
    ],
)
def test_docstring_table(doc, prefix, expected):
    assert fix_multiline_docstring(doc, prefix) == expected
