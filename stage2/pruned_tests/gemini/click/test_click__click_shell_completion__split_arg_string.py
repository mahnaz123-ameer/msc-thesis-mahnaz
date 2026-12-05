import pytest
from click.shell_completion import split_arg_string


def test_normal_splitting():
    """Test standard argument splitting with spaces and various quotes."""
    result = split_arg_string('foo bar "baz qux" \'single quotes\'')
    assert result == ["foo", "bar", "baz qux", "single quotes"]


def test_empty_string():
    """Test splitting an empty string or string with only whitespace."""
    assert split_arg_string("") == []
    assert split_arg_string("   ") == []


def test_unclosed_single_quote():
    """Test that an unclosed single quote is handled gracefully."""
    result = split_arg_string("foo 'bar baz")
    assert result == ["foo", "bar baz"]


def test_unclosed_double_quote():
    """Test that an unclosed double quote is handled gracefully."""
    result = split_arg_string('foo "bar baz')
    assert result == ["foo", "bar baz"]


def test_trailing_escape():
    """Test that a trailing escape character is handled gracefully."""
    result = split_arg_string("foo bar\\")
    assert result == ["foo", "bar"]


def test_escaped_characters():
    """Test that properly escaped characters are parsed correctly."""
    result = split_arg_string("foo\\ bar baz")
    assert result == ["foo bar", "baz"]


def test_nested_quotes():
    """Test quotes inside other quotes or mixed quoting styles."""
    result = split_arg_string('foo "bar\'s" \'baz "qux"\'')
    assert result == ["foo", "bar's", 'baz "qux"']


def test_multiple_spaces():
    """Test that multiple spaces between tokens are ignored correctly."""
    result = split_arg_string("foo    bar\t\tbaz")
    assert result == ["foo", "bar", "baz"]


def test_unclosed_quote_with_trailing_escape():
    """Test complex incomplete strings like unclosed quotes combined with escapes."""
    result = split_arg_string('foo "bar\\')
    assert result == ["foo", "bar\\"]
