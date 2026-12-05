import pytest

from click.shell_completion import split_arg_string


def test_simple_split():
    assert split_arg_string("a b c") == ["a", "b", "c"]


def test_empty_string():
    assert split_arg_string("") == []


def test_whitespace_only():
    assert split_arg_string("   \t  ") == []


def test_multiple_spaces_collapsed():
    assert split_arg_string("a    b") == ["a", "b"]


def test_double_quoted_token():
    assert split_arg_string('cmd "my file"') == ["cmd", "my file"]


def test_single_quoted_token():
    assert split_arg_string("cmd 'my file'") == ["cmd", "my file"]


def test_escaped_space():
    assert split_arg_string("my\\ file") == ["my file"]


def test_missing_closing_single_quote():
    assert split_arg_string("example 'my file") == ["example", "my file"]


def test_missing_closing_double_quote():
    assert split_arg_string('example "my file') == ["example", "my file"]


def test_incomplete_escape_at_end():
    assert split_arg_string("example my\\") == ["example", "my"]


def test_hash_is_not_comment():
    assert split_arg_string("a #b c") == ["a", "#b", "c"]


def test_options_preserved():
    assert split_arg_string("--name=value -v") == ["--name=value", "-v"]


def test_adjacent_quotes_concatenated():
    assert split_arg_string("a'b'\"c\"") == ["abc"]


def test_empty_quoted_string():
    assert split_arg_string("a '' b") == ["a", "", "b"]


def test_newlines_and_tabs_as_separators():
    assert split_arg_string("a\tb\nc") == ["a", "b", "c"]


def test_unicode_tokens():
    assert split_arg_string("héllo wörld") == ["héllo", "wörld"]


def test_only_open_quote():
    assert split_arg_string("'") == [""]


def test_matches_shlex_for_complete_input():
    import shlex

    s = "git commit -m 'initial commit' --amend"
    assert split_arg_string(s) == shlex.split(s)


def test_returns_list():
    assert isinstance(split_arg_string("x"), list)


def test_non_string_input_raises():
    with pytest.raises((AttributeError, TypeError)):
        split_arg_string(123)
