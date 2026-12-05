import pytest

from click.shell_completion import BashComplete
from click.shell_completion import FishComplete
from click.shell_completion import ShellComplete
from click.shell_completion import ZshComplete
from click.shell_completion import add_completion_class
from click.shell_completion import get_completion_class


def test_bash_returns_bash_complete():
    assert get_completion_class("bash") is BashComplete


def test_zsh_returns_zsh_complete():
    assert get_completion_class("zsh") is ZshComplete


def test_fish_returns_fish_complete():
    assert get_completion_class("fish") is FishComplete


def test_returned_class_is_shell_complete_subclass():
    for shell in ("bash", "zsh", "fish"):
        cls = get_completion_class(shell)
        assert isinstance(cls, type)
        assert issubclass(cls, ShellComplete)


def test_returns_class_not_instance():
    assert not isinstance(get_completion_class("bash"), ShellComplete)


def test_unknown_shell_returns_none():
    assert get_completion_class("powershell-unknown") is None


def test_empty_string_returns_none():
    assert get_completion_class("") is None


def test_case_sensitive_lookup():
    assert get_completion_class("BASH") is None


def test_whitespace_not_stripped():
    assert get_completion_class(" bash ") is None


def test_custom_registered_shell():
    class MyShellComplete(ShellComplete):
        name = "my-test-shell-xyz"
        source_template = ""

    add_completion_class(MyShellComplete)
    assert get_completion_class("my-test-shell-xyz") is MyShellComplete


def test_unhashable_input_raises_type_error():
    with pytest.raises(TypeError):
        get_completion_class(["bash"])
