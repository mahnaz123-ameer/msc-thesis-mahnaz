import pytest
import click
from click.testing import CliRunner
from click.decorators import help_option


def _make(*decls, **kwargs):
    @click.command(add_help_option=False)
    @help_option(*decls, **kwargs)
    def cli():
        """Command docstring."""
        click.echo("ran")

    return cli


def test_help_option_default_prints_help():
    cli = _make()
    result = CliRunner().invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "Command docstring." in result.output
    assert "Usage" in result.output
    assert "ran" not in result.output


def test_help_option_not_passed_runs_command():
    cli = _make()
    result = CliRunner().invoke(cli, [])
    assert result.exit_code == 0
    assert "ran" in result.output


def test_help_option_custom_names():
    cli = _make("-h", "--halp")
    runner = CliRunner()
    r1 = runner.invoke(cli, ["-h"])
    r2 = runner.invoke(cli, ["--halp"])
    assert r1.exit_code == 0 and "Usage" in r1.output
    assert r2.exit_code == 0 and "Usage" in r2.output


def test_help_option_custom_names_replace_default():
    cli = _make("-h")
    result = CliRunner().invoke(cli, ["--help"])
    assert result.exit_code != 0
    assert "No such option" in result.output


def test_help_option_default_help_text_shown():
    cli = _make()
    result = CliRunner().invoke(cli, ["--help"])
    assert "Show this message and exit." in result.output


def test_help_option_custom_help_text():
    cli = _make(help="Display usage info.")
    result = CliRunner().invoke(cli, ["--help"])
    assert "Display usage info." in result.output


def test_help_option_is_eager_and_flag():
    cli = _make()
    params = [p for p in cli.params if "--help" in p.opts]
    assert len(params) == 1
    p = params[0]
    assert p.is_flag is True
    assert p.is_eager is True
    assert p.expose_value is False


def test_help_option_eager_before_required_option():
    @click.command(add_help_option=False)
    @help_option()
    @click.option("--name", required=True)
    def cli(name):
        click.echo(name)

    result = CliRunner().invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "Usage" in result.output


def test_help_option_returns_decorator():
    dec = help_option()
    assert callable(dec)


def test_help_option_custom_callback():
    called = []

    def cb(ctx, param, value):
        if value:
            called.append(True)

    cli = _make(callback=cb)
    result = CliRunner().invoke(cli, ["--help"])
    assert called == [True]
    assert "ran" in result.output


def test_help_option_resilient_parsing_does_not_exit():
    cli = _make()
    ctx = cli.make_context("cli", ["--help"], resilient_parsing=True)
    assert ctx is not None


def test_help_option_on_group():
    @click.group(add_help_option=False)
    @help_option("--info")
    def cli():
        """Group doc."""

    result = CliRunner().invoke(cli, ["--info"])
    assert result.exit_code == 0
    assert "Group doc." in result.output


def test_help_option_invalid_decl_raises():
    with pytest.raises(TypeError):
        @click.command(add_help_option=False)
        @help_option("help")
        def cli():
            pass
