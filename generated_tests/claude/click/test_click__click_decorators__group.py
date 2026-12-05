import pytest
import click
from click.testing import CliRunner
from click.decorators import group


def test_group_bare_decorator_creates_group():
    @group
    def cli():
        pass

    assert isinstance(cli, click.Group)
    assert cli.name == "cli"


def test_group_called_without_args():
    @group()
    def cli():
        pass

    assert isinstance(cli, click.Group)
    assert cli.name == "cli"


def test_group_with_explicit_name():
    @group("my-tool")
    def cli():
        pass

    assert cli.name == "my-tool"


def test_group_with_name_keyword():
    @group(name="other")
    def cli():
        pass

    assert cli.name == "other"


def test_group_underscore_name_converted_to_dash():
    @group()
    def my_cli():
        pass

    assert my_cli.name == "my-cli"


def test_group_name_strips_group_suffix():
    @group()
    def tools_group():
        pass

    assert tools_group.name == "tools"


def test_group_docstring_becomes_help():
    @group()
    def cli():
        """Main entry point."""

    assert "Main entry point." in cli.help


def test_group_can_add_subcommands_and_invoke():
    @group()
    def cli():
        pass

    @cli.command()
    def hello():
        click.echo("hello world")

    result = CliRunner().invoke(cli, ["hello"])
    assert result.exit_code == 0
    assert "hello world" in result.output


def test_group_help_lists_subcommands():
    @group()
    def cli():
        """Top level."""

    @cli.command()
    def sub():
        """A subcommand."""

    result = CliRunner().invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "sub" in result.output
    assert "Top level." in result.output


def test_group_unknown_subcommand_errors():
    @group()
    def cli():
        pass

    @cli.command()
    def known():
        pass

    result = CliRunner().invoke(cli, ["unknown"])
    assert result.exit_code != 0
    assert "No such command" in result.output


def test_group_invoke_without_command():
    calls = []

    @group(invoke_without_command=True)
    def cli():
        calls.append("cli")

    result = CliRunner().invoke(cli, [])
    assert result.exit_code == 0
    assert calls == ["cli"]


def test_group_without_command_shows_usage():
    @group()
    def cli():
        pass

    @cli.command()
    def a():
        pass

    result = CliRunner().invoke(cli, [])
    assert "Usage" in result.output


def test_group_custom_cls():
    class MyGroup(click.Group):
        pass

    @group(cls=MyGroup)
    def cli():
        pass

    assert isinstance(cli, MyGroup)


def test_group_with_options():
    @group()
    @click.option("--verbose", is_flag=True)
    def cli(verbose):
        click.echo(f"verbose={verbose}")

    @cli.command()
    def run():
        click.echo("run")

    result = CliRunner().invoke(cli, ["--verbose", "run"])
    assert result.exit_code == 0
    assert "verbose=True" in result.output
    assert "run" in result.output


def test_group_nested_groups():
    @group()
    def cli():
        pass

    @cli.group()
    def sub():
        pass

    @sub.command()
    def leaf():
        click.echo("leaf!")

    result = CliRunner().invoke(cli, ["sub", "leaf"])
    assert result.exit_code == 0
    assert "leaf!" in result.output


def test_group_applied_to_command_raises():
    with pytest.raises(TypeError):
        @group()
        @click.command()
        def cli():
            pass


def test_group_applied_to_non_callable_raises():
    with pytest.raises((TypeError, AttributeError)):
        group()(42)
