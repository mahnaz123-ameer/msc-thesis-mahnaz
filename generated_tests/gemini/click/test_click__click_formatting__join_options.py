import pytest
from click.formatting import join_options


def test_join_options_short_and_long():
    text, has_slash = join_options(["--verbose", "-v"])
    assert text == "-v, --verbose"
    assert has_slash is False


def test_join_options_with_slash_prefix():
    text, has_slash = join_options(["/h", "--help", "-?"])
    assert has_slash is True
    assert text == "/h, -?, --help"


def test_join_options_empty():
    text, has_slash = join_options([])
    assert text == ""
    assert has_slash is False


def test_join_options_single():
    text, has_slash = join_options(["--flag"])
    assert text == "--flag"
    assert has_slash is False


def test_join_options_invalid_type():
    with pytest.raises(TypeError):
        join_options(None)
