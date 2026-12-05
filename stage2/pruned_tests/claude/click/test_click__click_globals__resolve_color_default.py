import pytest
import click
from click.globals import resolve_color_default


def test_explicit_true_returned():
    assert resolve_color_default(True) is True


def test_explicit_false_returned():
    assert resolve_color_default(False) is False


def test_none_without_context_returns_none():
    assert resolve_color_default() is None
    assert resolve_color_default(None) is None


def test_uses_context_color_true():
    ctx = click.Context(click.Command("x"), color=True)
    with ctx:
        assert resolve_color_default() is True


def test_uses_context_color_false():
    ctx = click.Context(click.Command("x"), color=False)
    with ctx:
        assert resolve_color_default() is False


def test_context_color_default_none():
    ctx = click.Context(click.Command("x"))
    with ctx:
        assert resolve_color_default() is None


def test_explicit_value_overrides_context():
    ctx = click.Context(click.Command("x"), color=True)
    with ctx:
        assert resolve_color_default(False) is False


def test_child_context_inherits_color():
    parent = click.Context(click.Command("p"), color=True)
    child = click.Context(click.Command("c"), parent=parent)
    with child:
        assert resolve_color_default() is True


def test_after_context_exit_returns_none():
    ctx = click.Context(click.Command("x"), color=True)
    with ctx:
        pass
    assert resolve_color_default() is None


def test_non_bool_value_returned_unchanged():
    assert resolve_color_default(1) == 1
    assert resolve_color_default("yes") == "yes"


def test_inside_command_invocation():
    from click.testing import CliRunner

    seen = []

    @click.command()
    def cli():
        seen.append(resolve_color_default())

    CliRunner().invoke(cli, [], color=True)
    assert seen == [True]
