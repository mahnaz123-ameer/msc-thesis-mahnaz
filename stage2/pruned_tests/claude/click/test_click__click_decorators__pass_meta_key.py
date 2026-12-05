import pytest

import click
from click.testing import CliRunner
from click.decorators import pass_meta_key


def _ctx():
    return click.Context(click.Command("test"))


def test_returns_decorator():
    assert callable(pass_meta_key("key"))


def test_passes_meta_value_as_first_argument():
    @pass_meta_key("db")
    def f(db):
        return db

    ctx = _ctx()
    with ctx:
        ctx.meta["db"] = "connection"
        assert f() == "connection"


def test_additional_positional_and_keyword_args_forwarded():
    @pass_meta_key("prefix")
    def f(prefix, a, b=0):
        return f"{prefix}:{a}:{b}"

    ctx = _ctx()
    with ctx:
        ctx.meta["prefix"] = "P"
        assert f(1, b=2) == "P:1:2"


def test_meta_value_can_be_any_object():
    sentinel = object()

    @pass_meta_key("obj")
    def f(obj):
        return obj

    ctx = _ctx()
    with ctx:
        ctx.meta["obj"] = sentinel
        assert f() is sentinel


def test_none_meta_value():
    @pass_meta_key("maybe")
    def f(value):
        return value

    ctx = _ctx()
    with ctx:
        ctx.meta["maybe"] = None
        assert f() is None


def test_wrapper_preserves_function_metadata():
    def original(value):
        """Original docstring."""
        return value

    wrapped = pass_meta_key("k")(original)
    assert wrapped.__name__ == "original"
    assert wrapped.__doc__ == "Original docstring."
    assert wrapped is not original


def test_default_doc_description():
    deco = pass_meta_key("my_key")
    assert deco.__doc__ == (
        "Decorator that passes the 'my_key' key from :attr:`click.Context.meta`"
        " as the first argument to the decorated function."
    )


def test_custom_doc_description():
    deco = pass_meta_key("my_key", doc_description="the database")
    assert deco.__doc__ == (
        "Decorator that passes the database as the first argument"
        " to the decorated function."
    )


def test_works_inside_click_command():
    pass_config = pass_meta_key("config")

    @pass_config
    def helper(config):
        return config["name"]

    @click.command()
    @click.pass_context
    def cli(ctx):
        ctx.meta["config"] = {"name": "demo"}
        click.echo(helper())

    result = CliRunner().invoke(cli, [])
    assert result.exit_code == 0
    assert result.output == "demo\n"


def test_meta_shared_with_child_context():
    @pass_meta_key("shared")
    def f(value):
        return value

    parent = _ctx()
    with parent:
        parent.meta["shared"] = 123
        child = click.Context(click.Command("child"), parent=parent)
        with child:
            assert f() == 123


def test_missing_key_raises_key_error():
    @pass_meta_key("missing")
    def f(value):
        return value

    with _ctx():
        with pytest.raises(KeyError):
            f()


def test_no_active_context_raises_runtime_error():
    @pass_meta_key("key")
    def f(value):
        return value

    with pytest.raises(RuntimeError):
        f()


def test_keyword_only_doc_description():
    with pytest.raises(TypeError):
        pass_meta_key("key", "description")
