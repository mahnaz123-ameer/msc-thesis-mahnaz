import pytest
from requests.utils import unquote_header_value


def test_unquoted_value_unchanged():
    assert unquote_header_value("value") == "value"


def test_quoted_value():
    assert unquote_header_value('"value"') == "value"


def test_empty_string():
    assert unquote_header_value("") == ""


def test_empty_quoted():
    assert unquote_header_value('""') == ""


def test_single_quote_char():
    assert unquote_header_value('"') == ""


def test_only_leading_quote():
    assert unquote_header_value('"value') == '"value'


def test_only_trailing_quote():
    assert unquote_header_value('value"') == 'value"'


def test_escaped_backslash():
    assert unquote_header_value('"a\\\\b"') == "a\\b"


def test_escaped_quote():
    assert unquote_header_value('"say \\"hi\\""') == 'say "hi"'


def test_unquoted_escapes_not_processed():
    assert unquote_header_value('a\\"b') == 'a\\"b'


def test_filename_unc_path_kept():
    value = '"\\\\server\\share\\file.txt"'
    assert unquote_header_value(value, is_filename=True) == "\\\\server\\share\\file.txt"


def test_unc_path_without_filename_flag_collapsed():
    value = '"\\\\server\\share"'
    assert unquote_header_value(value) == "\\server\\share"


def test_filename_non_unc_path_unescaped():
    assert unquote_header_value('"C:\\\\foo\\\\bar.txt"', is_filename=True) == "C:\\foo\\bar.txt"


def test_single_quotes_not_removed():
    assert unquote_header_value("'value'") == "'value'"


def test_non_string_raises():
    with pytest.raises(TypeError):
        unquote_header_value(123)
