import pytest

from black.strings import fix_multiline_docstring






def test_removes_leading_and_trailing_whitespace_from_first_line():
    docstring = "    Description.    \n        First line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line."
    )














def test_single_line_docstring_with_whitespace():
    assert fix_multiline_docstring("   Description.   ", "") == "Description."


def test_empty_indentation():
    docstring = "Description.\nFirst line.\nSecond line."

    assert fix_multiline_docstring(docstring, "    ") == docstring






def test_blank_lines_do_not_receive_prefix():
    docstring = "Description.\n    First line.\n\n    Second line."

    assert fix_multiline_docstring(docstring, ">> ") == (
        "Description.\n>> First line.\n\n>> Second line."
    )
















def test_doctest_with_tabs_returns_original_docstring():
    docstring = "Example:\n\t>>> print('hello')\n\thello"

    assert fix_multiline_docstring(docstring, "    ") == docstring




def test_doctest_preserves_trailing_whitespace():
    docstring = "Example:\n    >>> print('hello')  \n    hello  "

    assert fix_multiline_docstring(docstring, "") == (
        "Example:\n>>> print('hello')  \nhello  "
    )












def test_handles_newline_only_docstring():
    assert fix_multiline_docstring("\n", "") == "\n"






def test_empty_docstring_raises_assertion_error():
    with pytest.raises(
        AssertionError,
        match="INTERNAL ERROR: Multiline docstrings cannot be empty",
    ):
        fix_multiline_docstring("", "")


def test_none_docstring_raises_assertion_error():
    with pytest.raises(AssertionError):
        fix_multiline_docstring(None, "")


def test_integer_docstring_raises_attribute_error():
    with pytest.raises(AttributeError):
        fix_multiline_docstring(123, "")


def test_list_docstring_raises_attribute_error():
    with pytest.raises(AttributeError):
        fix_multiline_docstring(["Description."], "")


def test_none_prefix_raises_type_error():
    with pytest.raises(TypeError):
        fix_multiline_docstring("Description.\n    First line.", None)


def test_integer_prefix_raises_type_error():
    with pytest.raises(TypeError):
        fix_multiline_docstring("Description.\n    First line.", 123)


def test_list_prefix_raises_type_error():
    with pytest.raises(TypeError):
        fix_multiline_docstring("Description.\n    First line.", ["    "])


def test_result_is_string():
    result = fix_multiline_docstring("Description.\n    First line.", "")

    assert isinstance(result, str)


