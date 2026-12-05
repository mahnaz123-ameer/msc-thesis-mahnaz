from requests.utils import unquote_header_value


def test_unquote_header_value_quoted():
    assert unquote_header_value('"hello world"') == "hello world"
    assert unquote_header_value('"say \"hi\""') == 'say "hi"'
    assert unquote_header_value('"C:\\foo\\bar.txt"') == "C:\\foo\\bar.txt"


def test_unquote_header_value_unc_filename():
    assert unquote_header_value('"\\\\server\\share"', is_filename=True) == "\\\\server\\share"
    assert unquote_header_value('"\\\\server\\share"', is_filename=False) == "\\server\\share"


def test_unquote_header_value_unquoted_or_empty():
    assert unquote_header_value("plain") == "plain"
    assert unquote_header_value('"only_start') == '"only_start'
    assert unquote_header_value("") == ""


def test_unquote_header_value_none():
    assert unquote_header_value(None) is None
