import pytest

from black.strings import fix_multiline_docstring


def test_removes_common_indentation():
    docstring = "Description.\n        First line.\n        Second line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\nSecond line."
    )


def test_adds_prefix_to_indented_lines():
    docstring = "Description.\n    First line.\n    Second line."

    assert fix_multiline_docstring(docstring, "    ") == (
        "Description.\n    First line.\n    Second line."
    )


def test_removes_leading_and_trailing_whitespace_from_first_line():
    docstring = "    Description.    \n        First line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line."
    )


def test_preserves_relative_indentation():
    docstring = "Description.\n    First line.\n        Nested line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\n    Nested line."
    )


def test_preserves_blank_lines():
    docstring = "Description.\n    First line.\n\n    Second line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\n\nSecond line."
    )


def test_preserves_multiple_blank_lines():
    docstring = "Description.\n    First line.\n\n\n    Second line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\n\n\nSecond line."
    )


def test_removes_trailing_whitespace_from_non_doctest_lines():
    docstring = "Description.\n    First line.   \n    Second line.   "

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\nSecond line."
    )


def test_preserves_final_blank_line():
    docstring = "Description.\n    First line.\n    "

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\n"
    )


def test_single_line_docstring():
    assert fix_multiline_docstring("Description.", "    ") == "Description."


def test_single_line_docstring_with_whitespace():
    assert fix_multiline_docstring("   Description.   ", "") == "Description."


def test_empty_indentation():
    docstring = "Description.\nFirst line.\nSecond line."

    assert fix_multiline_docstring(docstring, "    ") == docstring


def test_prefix_with_multiple_characters():
    docstring = "Description.\n    First line.\n    Second line."

    assert fix_multiline_docstring(docstring, ">> ") == (
        "Description.\n>> First line.\n>> Second line."
    )


def test_prefix_preserves_nested_indentation():
    docstring = "Description.\n    First line.\n        Nested line."

    assert fix_multiline_docstring(docstring, ">> ") == (
        "Description.\n>> First line.\n>>     Nested line."
    )


def test_blank_lines_do_not_receive_prefix():
    docstring = "Description.\n    First line.\n\n    Second line."

    assert fix_multiline_docstring(docstring, ">> ") == (
        "Description.\n>> First line.\n\n>> Second line."
    )


def test_handles_whitespace_only_lines():
    docstring = "Description.\n    First line.\n        \n    Second line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\n\nSecond line."
    )


def test_handles_tabs_without_doctest():
    docstring = "Description.\n\tFirst line.\n\tSecond line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\nSecond line."
    )


def test_expands_tabs_using_eight_column_stops():
    docstring = "Description.\n\tFirst line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line."
    )


def test_handles_mixed_spaces_and_tabs():
    docstring = "Description.\n\t    First line.\n\t    Second line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\nSecond line."
    )


def test_preserves_doctest_content():
    docstring = "Example:\n    >>> print('hello')\n    hello"

    assert fix_multiline_docstring(docstring, "    ") == (
        "Example:\n    >>> print('hello')\n    hello"
    )


def test_reindents_doctest_without_tabs():
    docstring = "Example:\n        >>> print('hello')\n        hello"

    assert fix_multiline_docstring(docstring, "") == (
        "Example:\n>>> print('hello')\nhello"
    )


def test_doctest_preserves_leading_whitespace_on_first_line():
    docstring = "    Example:\n        >>> print('hello')\n        hello"

    assert fix_multiline_docstring(docstring, "") == (
        "Example:\n>>> print('hello')\nhello"
    )


def test_doctest_with_tabs_returns_original_docstring():
    docstring = "Example:\n\t>>> print('hello')\n\thello"

    assert fix_multiline_docstring(docstring, "    ") == docstring


def test_doctest_with_tab_anywhere_returns_original_docstring():
    docstring = "Example:\n    >>> print('hello')\n\toutput"

    assert fix_multiline_docstring(docstring, "") == docstring


def test_doctest_preserves_trailing_whitespace():
    docstring = "Example:\n    >>> print('hello')  \n    hello  "

    assert fix_multiline_docstring(docstring, "") == (
        "Example:\n>>> print('hello')  \nhello  "
    )


def test_doctest_with_blank_lines():
    docstring = "Example:\n    >>> print('hello')\n\n    hello"

    assert fix_multiline_docstring(docstring, "") == (
        "Example:\n>>> print('hello')\n\nhello"
    )


def test_doctest_with_multiple_examples():
    docstring = (
        "Examples:\n"
        "    >>> 1 + 1\n"
        "    2\n"
        "\n"
        "    >>> 2 + 2\n"
        "    4"
    )

    assert fix_multiline_docstring(docstring, "") == (
        "Examples:\n"
        ">>> 1 + 1\n"
        "2\n"
        "\n"
        ">>> 2 + 2\n"
        "4"
    )


def test_handles_unicode_characters():
    docstring = "Description.\n    café\n    你好"

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\ncafé\n你好"
    )


def test_handles_special_characters():
    docstring = "Description.\n    <tag>&value;\n    @decorator"

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\n<tag>&value;\n@decorator"
    )


def test_handles_carriage_return_newlines():
    docstring = "Description.\r\n    First line.\r\n    Second line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\nFirst line.\nSecond line."
    )


def test_handles_newline_only_docstring():
    assert fix_multiline_docstring("\n", "") == "\n"


def test_handles_first_line_with_only_whitespace():
    docstring = "    \n        First line."

    assert fix_multiline_docstring(docstring, "") == "\nFirst line."


def test_handles_lines_with_different_indentation():
    docstring = "Description.\n      First line.\n    Second line."

    assert fix_multiline_docstring(docstring, "") == (
        "Description.\n  First line.\nSecond line."
    )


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


def test_result_uses_newline_separators():
    docstring = "Description.\r\n    First line.\r\n    Second line."

    result = fix_multiline_docstring(docstring, "")

    assert "\r" not in result
    assert result == "Description.\nFirst line.\nSecond line."
