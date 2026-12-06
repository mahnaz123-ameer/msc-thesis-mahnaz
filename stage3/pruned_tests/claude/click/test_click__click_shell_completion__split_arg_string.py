import pytest

from click.shell_completion import split_arg_string




def test_empty_string():
    assert split_arg_string("") == []






def test_double_quoted_token():
    assert split_arg_string('cmd "my file"') == ["cmd", "my file"]




def test_escaped_space():
    assert split_arg_string("my\\ file") == ["my file"]








def test_hash_is_not_comment():
    assert split_arg_string("a #b c") == ["a", "#b", "c"]


def test_options_preserved():
    assert split_arg_string("--name=value -v") == ["--name=value", "-v"]




def test_empty_quoted_string():
    assert split_arg_string("a '' b") == ["a", "", "b"]








def test_matches_shlex_for_complete_input():
    import shlex

    s = "git commit -m 'initial commit' --amend"
    assert split_arg_string(s) == shlex.split(s)


def test_returns_list():
    assert isinstance(split_arg_string("x"), list)


def test_non_string_input_raises():
    with pytest.raises((AttributeError, TypeError)):
        split_arg_string(123)
