from unittest.mock import patch
import pytest

from click.core import Command, Context
from click.decorators import version_option
from click.testing import CliRunner


def test_version_option_explicit_version_and_default_message():
    @version_option("1.2.3", prog_name="demo")
    def cli():
        pass

    runner = CliRunner()
    result = runner.invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "demo, version 1.2.3" in result.output


def test_version_option_custom_param_decls_and_message_placeholders():
    @version_option(
        "2.0.0",
        "-V",
        "--ver",
        package_name="my-pkg",
        prog_name="mycli",
        message="%(package)s [%(prog)s] v%(version)s",
    )
    def cli():
        pass

    runner = CliRunner()
    result = runner.invoke(cli, ["-V"])

    assert result.exit_code == 0
    assert result.output.strip() == "my-pkg [mycli] v2.0.0"


def test_version_option_detects_version_from_package_name():
    @version_option(package_name="sample-dist", prog_name="app")
    def cli():
        pass

    with patch("importlib.metadata.version", return_value="4.5.6") as ver_mock:
        runner = CliRunner()
        result = runner.invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "app, version 4.5.6" in result.output
    ver_mock.assert_called_once_with("sample-dist")


def test_version_option_resolves_top_level_module_to_single_distribution():
    @version_option(package_name="PIL", prog_name="imgtool")
    def cli():
        pass

    def fake_version(name: str) -> str:
        if name == "PIL":
            raise __import__("importlib.metadata").metadata.PackageNotFoundError(name)
        if name == "Pillow":
            return "10.3.0"
        raise AssertionError(f"Unexpected package {name}")

    with (
        patch("importlib.metadata.version", side_effect=fake_version),
        patch(
            "importlib.metadata.packages_distributions",
            return_value={"PIL": ["Pillow"]},
        ),
    ):
        runner = CliRunner()
        result = runner.invoke(cli, ["--version"])

    assert result.exit_code == 0
    assert "imgtool, version 10.3.0" in result.output


def test_version_option_not_invoked_and_resilient_parsing_edge_cases():
    @version_option("0.1.0", prog_name="app")
    def cli():
        pass

    runner = CliRunner()
    no_flag = runner.invoke(cli, [])
    assert no_flag.exit_code == 0
    assert no_flag.output == ""

    cmd = Command(name="cli")
    param = version_option("0.1.0", prog_name="app")(cmd).params[0]
    ctx = Context(cmd, resilient_parsing=True)
    assert param.callback(ctx, param, True) is None


def test_version_option_missing_or_ambiguous_or_undetectable_version_raises_runtime_error():
    @version_option(package_name="missing-pkg", prog_name="app")
    def cli_missing():
        pass

    with (
        patch(
            "importlib.metadata.version",
            side_effect=__import__("importlib.metadata").metadata.PackageNotFoundError(
                "missing-pkg"
            ),
        ),
        patch("importlib.metadata.packages_distributions", return_value={}),
    ):
        runner = CliRunner()
        res_missing = runner.invoke(cli_missing, ["--version"])
        assert res_missing.exit_code != 0
        assert isinstance(res_missing.exception, RuntimeError)

    @version_option(package_name="ambiguous-mod", prog_name="app")
    def cli_ambiguous():
        pass

    with (
        patch(
            "importlib.metadata.version",
            side_effect=__import__("importlib.metadata").metadata.PackageNotFoundError(
                "ambiguous-mod"
            ),
        ),
        patch(
            "importlib.metadata.packages_distributions",
            return_value={"ambiguous-mod": ["dist-a", "dist-b"]},
        ),
    ):
        runner = CliRunner()
        res_ambiguous = runner.invoke(cli_ambiguous, ["--version"])
        assert res_ambiguous.exit_code != 0
        assert isinstance(res_ambiguous.exception, RuntimeError)


def test_version_option_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        version_option("1.0.0", unknown_option_kwarg=True)  # type: ignore[call-arg]

    decorator = version_option("1.0.0")
    with pytest.raises(AttributeError):
        decorator("not-a-command")  # type: ignore[arg-type]
