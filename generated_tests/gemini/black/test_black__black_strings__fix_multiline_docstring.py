import pytest

from black.strings import fix_multiline_docstring


def test_fix_multiline_docstring_indents_body_lines():
    docstring = "First line.\n\n        Body line 1.\n        Body line 2.\n    "
    expected = "First line.\n\n    Body line 1.\n    Body line 2.\n    "

    assert fix_multiline_docstring(docstring, "    ") == expected


def test_fix_multiline_docstring_single_line_edge_case():
    docstring = "  Single line summary.  "
    assert fix_multiline_docstring(docstring, "    ") == "Single line summary."


def test_fix_multiline_docstring_doctest_with_tabs_returns_as_is():
    docstring = "Summary.\n\n\t>>> 2 + 2\n\t4\n"
    assert fix_multiline_docstring(docstring, "    ") == docstring


def test_fix_multiline_docstring_doctest_without_tabs_keeps_trailing_spaces():
    docstring = "Summary.\n\n    >>> 'a '\n    'a '\n    "
    expected = "Summary.\n\n  >>> 'a '\n  'a '\n  "

    assert fix_multiline_docstring(docstring, "  ") == expected


def test_fix_multiline_docstring_empty_blank_lines_and_empty_prefix():
    docstring = "Title\n\n      Alpha\n      \n      Beta\n      "
    expected = "Title\n\nAlpha\n\nBeta\n"

    assert fix_multiline_docstring(docstring, "") == expected


def test_fix_multiline_docstring_empty_docstring_raises_assertion_error():
    with pytest.raises(AssertionError, match="INTERNAL ERROR"):
        fix_multiline_docstring("", "    ")


def test_fix_multiline_docstring_invalid_types_raise_expected_exceptions():
    with pytest.raises(AssertionError):
        fix_multiline_docstring(None, "    ")  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        fix_multiline_docstring("First\n    Second", 123)  # type: ignore[arg-type]
