import pytest

import click
from click.testing import CliRunner
from click.decorators import option


def test_returns_callable_decorator():
    assert callable(option("--name"))


def test_decorator_returns_same_function():
    def f(name):
        pass

    assert option("--name")(f) is f


def test_attaches_option_to_function():
    @option("--name")
    def f(name):
        pass

    params = f.__click_params__
    assert len(params) == 1
    assert isinstance(params[0], click.Option)
    assert params[0].name == "name"
    assert "--name" in params[0].opts


def test_short_and_long_declarations():
    @option("-n", "--name")
    def f(name):
        pass

    param = f.__click_params__[0]
    assert "-n" in param.opts
    assert "--name" in param.opts
    assert param.name == "name"


def test_explicit_python_name():
    @option("--some-flag", "custom_name")
    def f(custom_name):
        pass

    assert f.__click_params__[0].name == "custom_name"


def test_dashes_converted_to_underscores():
    @option("--dry-run", is_flag=True)
    def f(dry_run):
        pass

    assert f.__click_params__[0].name == "dry_run"


def test_value_passed_through_command():
    @click.command()
    @option("--name", default="World")
    def cli(name):
        click.echo(f"Hello {name}")

    runner = CliRunner()
    assert runner.invoke(cli, []).output == "Hello World\n"
    assert runner.invoke(cli, ["--name", "Click"]).output == "Hello Click\n"


def test_type_is_forwarded():
    @click.command()
    @option("--count", type=int, default=1)
    def cli(count):
        click.echo(repr(count * 2))

    result = CliRunner().invoke(cli, ["--count", "21"])
    assert result.exit_code == 0
    assert result.output == "42\n"


def test_flag_option():
    @click.command()
    @option("--verbose", is_flag=True)
    def cli(verbose):
        click.echo(repr(verbose))

    runner = CliRunner()
    assert runner.invoke(cli, []).output == "False\n"
    assert runner.invoke(cli, ["--verbose"]).output == "True\n"


def test_multiple_option():
    @click.command()
    @option("--item", multiple=True)
    def cli(item):
        click.echo(",".join(item))

    result = CliRunner().invoke(cli, ["--item", "a", "--item", "b"])
    assert result.output == "a,b\n"


def test_required_option_missing_fails():
    @click.command()
    @option("--name", required=True)
    def cli(name):
        pass

    result = CliRunner().invoke(cli, [])
    assert result.exit_code != 0
    assert "Missing option" in result.output


def test_invalid_type_value_fails():
    @click.command()
    @option("--count", type=int)
    def cli(count):
        pass

    result = CliRunner().invoke(cli, ["--count", "abc"])
    assert result.exit_code == 2
    assert "Invalid value" in result.output


def test_custom_cls():
    class MyOption(click.Option):
        pass

    @option("--name", cls=MyOption)
    def f(name):
        pass

    assert isinstance(f.__click_params__[0], MyOption)


def test_cls_none_uses_default_option():
    @option("--name", cls=None)
    def f(name):
        pass

    assert type(f.__click_params__[0]) is click.Option


def test_multiple_options_recorded():
    @option("--a")
    @option("--b")
    def f(a, b):
        pass

    assert {p.name for p in f.__click_params__} == {"a", "b"}


def test_applied_to_command_object():
    @click.command()
    def cli():
        pass

    assert option("--x")(cli) is cli
    assert any(p.name == "x" for p in cli.params)


def test_no_declarations_raises_type_error():
    def f():
        pass

    with pytest.raises(TypeError):
        option()(f)


def test_name_without_option_flag_raises_type_error():
    def f(name):
        pass

    with pytest.raises(TypeError):
        option("name")(f)


def test_unknown_attribute_raises_type_error():
    def f(name):
        pass

    with pytest.raises(TypeError):
        option("--name", not_a_real_kwarg=1)(f)
