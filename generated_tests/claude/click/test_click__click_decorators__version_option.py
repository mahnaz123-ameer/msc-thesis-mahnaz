import pytest
import click
from click.testing import CliRunner

from click.decorators import version_option


def _make_cli(*args, **kwargs):
    @click.command()
    @version_option(*args, **kwargs)
    def cli():
        click.echo("ran")

    return cli


def test_explicit_version_default_message():
    cli = _make_cli("1.2.3", prog_name="mytool")
    result = CliRunner().invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert result.output == "mytool, version 1.2.3\n"


def test_prog_name_detected_from_info_name():
    cli = _make_cli("0.1")
    result = CliRunner().invoke(cli, ["--version"], prog_name="detected")
    assert result.exit_code == 0
    assert result.output == "detected, version 0.1\n"


def test_custom_message_with_all_placeholders():
    cli = _make_cli(
        "2.0",
        package_name="pkg",
        prog_name="prog",
        message="%(prog)s|%(package)s|%(version)s",
    )
    result = CliRunner().invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert result.output.strip() == "prog|pkg|2.0"


def test_command_runs_normally_without_flag():
    cli = _make_cli("1.0", prog_name="x")
    result = CliRunner().invoke(cli, [])
    assert result.exit_code == 0
    assert result.output == "ran\n"


def test_version_is_eager_and_exits_before_command_body():
    cli = _make_cli("1.0", prog_name="x")
    result = CliRunner().invoke(cli, ["--version"])
    assert "ran" not in result.output


def test_custom_param_decls():
    cli = _make_cli("3.1", "-V", "--show-version", prog_name="p")
    runner = CliRunner()
    r1 = runner.invoke(cli, ["-V"])
    r2 = runner.invoke(cli, ["--show-version"])
    assert r1.output == "p, version 3.1\n"
    assert r2.output == "p, version 3.1\n"
    r3 = runner.invoke(cli, ["--version"])
    assert r3.exit_code != 0


def test_default_help_text_present():
    cli = _make_cli("1.0")
    result = CliRunner().invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "--version" in result.output
    assert "Show the version and exit." in result.output


def test_custom_help_text_via_kwargs():
    cli = _make_cli("1.0", help="Print it.")
    result = CliRunner().invoke(cli, ["--help"])
    assert "Print it." in result.output


def test_returns_decorator_callable():
    dec = version_option("1.0")
    assert callable(dec)


def test_option_param_attributes():
    cli = _make_cli("1.0")
    params = [p for p in cli.params if "--version" in p.opts]
    assert len(params) == 1
    p = params[0]
    assert p.is_flag
    assert p.is_eager
    assert p.expose_value is False


def test_version_with_package_name_installed():
    cli = _make_cli(package_name="pytest", prog_name="t")
    result = CliRunner().invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert result.output.startswith("t, version ")
    assert pytest.__version__ in result.output


def test_package_not_installed_raises_runtime_error():
    cli = _make_cli(package_name="definitely_not_a_real_pkg_xyz_123", prog_name="t")
    result = CliRunner().invoke(cli, ["--version"])
    assert result.exit_code != 0
    assert isinstance(result.exception, RuntimeError)
    assert "definitely_not_a_real_pkg_xyz_123" in str(result.exception)


def test_message_without_placeholders():
    cli = _make_cli("9.9", message="static text")
    result = CliRunner().invoke(cli, ["--version"])
    assert result.output == "static text\n"


def test_empty_version_string():
    cli = _make_cli("", prog_name="e")
    result = CliRunner().invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert result.output == "e, version \n"


def test_version_in_group():
    @click.group()
    @version_option("4.5", prog_name="grp")
    def grp():
        pass

    @grp.command()
    def sub():
        click.echo("sub")

    result = CliRunner().invoke(grp, ["--version"])
    assert result.exit_code == 0
    assert result.output == "grp, version 4.5\n"


def test_resilient_parsing_does_not_print():
    cli = _make_cli("1.0", prog_name="x")
    ctx = cli.make_context("x", ["--version"], resilient_parsing=True)
    assert ctx is not None
