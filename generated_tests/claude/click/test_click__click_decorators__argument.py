import pytest

import click
from click.testing import CliRunner
from click.decorators import argument


def test_returns_decorator_callable():
    deco = argument("name")
    assert callable(deco)


def test_decorator_returns_same_function():
    def f(name):
        return name

    assert argument("name")(f) is f


def test_attaches_argument_to_function():
    @argument("name")
    def f(name):
        pass

    params = f.__click_params__
    assert len(params) == 1
    assert isinstance(params[0], click.Argument)
    assert params[0].name == "name"


def test_multiple_arguments_are_recorded():
    @argument("dst")
    @argument("src")
    def f(src, dst):
        pass

    assert {p.name for p in f.__click_params__} == {"src", "dst"}


def test_works_with_command_and_receives_value():
    @click.command()
    @argument("name")
    def cli(name):
        click.echo(f"Hello {name}")

    result = CliRunner().invoke(cli, ["World"])
    assert result.exit_code == 0
    assert result.output == "Hello World\n"


def test_argument_order_in_command():
    @click.command()
    @argument("src")
    @argument("dst")
    def cli(src, dst):
        click.echo(f"{src}->{dst}")

    result = CliRunner().invoke(cli, ["a", "b"])
    assert result.exit_code == 0
    assert result.output == "a->b\n"


def test_attrs_are_forwarded_type():
    @click.command()
    @argument("count", type=int)
    def cli(count):
        click.echo(repr(count + 1))

    result = CliRunner().invoke(cli, ["41"])
    assert result.exit_code == 0
    assert result.output == "42\n"


def test_attrs_are_forwarded_nargs():
    @click.command()
    @argument("items", nargs=-1)
    def cli(items):
        click.echo(",".join(items))

    result = CliRunner().invoke(cli, ["a", "b", "c"])
    assert result.output == "a,b,c\n"


def test_optional_argument_with_default():
    @click.command()
    @argument("name", required=False, default="anon")
    def cli(name):
        click.echo(name)

    result = CliRunner().invoke(cli, [])
    assert result.exit_code == 0
    assert result.output == "anon\n"


def test_missing_required_argument_fails():
    @click.command()
    @argument("name")
    def cli(name):
        pass

    result = CliRunner().invoke(cli, [])
    assert result.exit_code != 0
    assert "Missing argument" in result.output


def test_custom_cls_is_used():
    class MyArgument(click.Argument):
        pass

    @argument("name", cls=MyArgument)
    def f(name):
        pass

    assert isinstance(f.__click_params__[0], MyArgument)


def test_cls_none_defaults_to_argument():
    @argument("name", cls=None)
    def f(name):
        pass

    assert type(f.__click_params__[0]) is click.Argument


def test_applied_to_existing_command_appends_param():
    @click.command()
    def cli():
        pass

    result = argument("name")(cli)
    assert result is cli
    assert any(p.name == "name" for p in cli.params)


def test_no_declarations_raises_type_error():
    def f():
        pass

    with pytest.raises(TypeError):
        argument()(f)


def test_too_many_declarations_raises_type_error():
    def f(a):
        pass

    with pytest.raises(TypeError):
        argument("a", "b")(f)


def test_unknown_attribute_raises_type_error():
    def f(name):
        pass

    with pytest.raises(TypeError):
        argument("name", not_a_real_option=True)(f)
